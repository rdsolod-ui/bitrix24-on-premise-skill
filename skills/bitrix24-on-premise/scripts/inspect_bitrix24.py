#!/usr/bin/env python3
"""Read-only structural inspection for Bitrix24 On-Premise installations."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


KEY_MODULES = (
    "main",
    "intranet",
    "crm",
    "rest",
    "tasks",
    "bizproc",
    "disk",
    "pull",
    "im",
    "imopenlines",
    "imbot",
    "highloadblock",
    "sale",
    "catalog",
    "security",
    "perfmon",
)
VERSION_PATTERNS = (
    re.compile(r"define\s*\(\s*['\"]SM_VERSION['\"]\s*,\s*['\"]([^'\"]+)"),
    re.compile(r"['\"]VERSION['\"]\s*=>\s*['\"]([^'\"]+)"),
)
DEBUG_TRUE_RE = re.compile(
    r"['\"]debug['\"]\s*=>\s*(?:true|['\"]Y['\"])", re.IGNORECASE
)
CRON_MARKER_RE = re.compile(r"\b(?:BX_CRONTAB|BX_CRONTAB_SUPPORT|NO_AGENT_CHECK)\b")
PUBLIC_TOOL_NAMES = (
    "bitrixsetup.php",
    "restore.php",
    "bitrix_server_test.php",
    "test_server.php",
)


@dataclass(frozen=True)
class Finding:
    severity: str
    code: str
    path: str
    message: str


def relative(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return str(path)


def read_text_safe(path: Path, limit: int = 1_000_000) -> str:
    """Read text without returning file contents to the caller's output."""
    try:
        data = path.read_bytes()
    except OSError:
        return ""
    return data[:limit].decode("utf-8-sig", errors="replace")


def parse_version(path: Path) -> str | None:
    text = read_text_safe(path, 100_000)
    for pattern in VERSION_PATTERNS:
        match = pattern.search(text)
        if match:
            return match.group(1).strip()
    return None


def module_versions(root: Path) -> dict[str, str | None]:
    result: dict[str, str | None] = {}
    for module in KEY_MODULES:
        if module == "main":
            candidates = (
                root / "bitrix" / "modules" / "main" / "include" / "version.php",
                root / "bitrix" / "modules" / "main" / "install" / "version.php",
            )
        else:
            candidates = (
                root / "bitrix" / "modules" / module / "install" / "version.php",
            )
        existing = next((path for path in candidates if path.is_file()), None)
        if existing is not None:
            result[module] = parse_version(existing)
    return result


def count_directories(path: Path, depth: int = 1, limit: int = 10_000) -> int:
    if not path.is_dir():
        return 0
    count = 0
    root_depth = len(path.parts)
    try:
        candidates = path.rglob("*")
        for candidate in candidates:
            if not candidate.is_dir():
                continue
            candidate_depth = len(candidate.parts) - root_depth
            if candidate_depth == depth:
                count += 1
                if count >= limit:
                    return count
    except OSError:
        return count
    return count


def git_core_findings(root: Path) -> list[Finding]:
    if not (root / ".git").exists():
        return []
    try:
        result = subprocess.run(
            [
                "git",
                "-C",
                str(root),
                "status",
                "--porcelain",
                "--untracked-files=no",
                "--",
                "bitrix",
            ],
            check=False,
            capture_output=True,
            text=True,
            timeout=15,
        )
    except (OSError, subprocess.SubprocessError):
        return []
    changed = [line for line in result.stdout.splitlines() if line.strip()]
    if not changed:
        return []
    return [
        Finding(
            "warning",
            "tracked-product-core-changes",
            "bitrix",
            f"Git reports {len(changed)} tracked change(s) under bitrix; verify that product-core edits are intentional and update-safe.",
        )
    ]


def discover(root: Path) -> dict:
    root = root.resolve()
    findings: list[Finding] = []
    main_dir = root / "bitrix" / "modules" / "main"
    modules_dir = root / "bitrix" / "modules"
    is_framework = main_dir.is_dir()

    if not is_framework:
        findings.append(
            Finding(
                "error",
                "bitrix-root-not-detected",
                ".",
                "No bitrix/modules/main directory was detected at the selected root.",
            )
        )

    versions = module_versions(root) if modules_dir.is_dir() else {}
    main_version = versions.get("main")
    if is_framework and not main_version:
        findings.append(
            Finding(
                "warning",
                "main-version-unresolved",
                "bitrix/modules/main",
                "The main module exists, but its version could not be parsed.",
            )
        )

    present_modules = {
        module: (root / "bitrix" / "modules" / module).is_dir()
        for module in KEY_MODULES
    }
    is_bitrix24_candidate = is_framework and (
        present_modules.get("intranet", False)
        or (present_modules.get("crm", False) and present_modules.get("rest", False))
    )
    if is_framework and not is_bitrix24_candidate:
        findings.append(
            Finding(
                "info",
                "bitrix24-markers-not-confirmed",
                "bitrix/modules",
                "Bitrix Framework was detected, but common boxed Bitrix24 module markers were not confirmed.",
            )
        )

    config_paths = {
        "settings": root / "bitrix" / ".settings.php",
        "dbconn": root / "bitrix" / "php_interface" / "dbconn.php",
        "legacy_init": root / "bitrix" / "php_interface" / "init.php",
        "local_init": root / "local" / "php_interface" / "init.php",
    }
    config_presence = {name: path.is_file() for name, path in config_paths.items()}

    settings_text = read_text_safe(config_paths["settings"], 500_000)
    if settings_text and DEBUG_TRUE_RE.search(settings_text):
        findings.append(
            Finding(
                "warning",
                "debug-enabled-marker",
                relative(config_paths["settings"], root),
                "A debug=true marker was detected; confirm that verbose debug output is disabled in production.",
            )
        )

    cron_marker_paths: list[str] = []
    for name in ("dbconn", "legacy_init", "local_init"):
        path = config_paths[name]
        if path.is_file() and CRON_MARKER_RE.search(read_text_safe(path, 500_000)):
            cron_marker_paths.append(relative(path, root))

    local_dir = root / "local"
    legacy_custom_dir = root / "bitrix" / "php_interface"
    if is_framework and not local_dir.is_dir() and legacy_custom_dir.is_dir():
        findings.append(
            Finding(
                "info",
                "legacy-customization-layout",
                relative(legacy_custom_dir, root),
                "Custom bootstrap may use the legacy bitrix/php_interface layout; inspect before moving or modernizing it.",
            )
        )

    public_tools = [name for name in PUBLIC_TOOL_NAMES if (root / name).is_file()]
    for name in public_tools:
        findings.append(
            Finding(
                "warning",
                "public-administration-tool-present",
                name,
                "An installation, restore, or diagnostic tool exists in the portal root; verify that it is removed or access-controlled.",
            )
        )

    findings.extend(git_core_findings(root))
    findings.sort(key=lambda item: (item.severity, item.code, item.path))

    customizations = {
        "local_exists": local_dir.is_dir(),
        "local_modules": count_directories(local_dir / "modules", depth=1),
        "local_component_namespaces": count_directories(
            local_dir / "components", depth=1
        ),
        "local_templates": count_directories(local_dir / "templates", depth=1),
        "local_php_interface": (local_dir / "php_interface").is_dir(),
        "legacy_php_interface": legacy_custom_dir.is_dir(),
    }

    summary = {
        "errors": sum(item.severity == "error" for item in findings),
        "warnings": sum(item.severity == "warning" for item in findings),
        "info": sum(item.severity == "info" for item in findings),
        "detected_key_modules": sum(present_modules.values()),
    }

    return {
        "root": str(root),
        "is_bitrix_framework": is_framework,
        "is_bitrix24_candidate": is_bitrix24_candidate,
        "main_version": main_version,
        "module_versions": versions,
        "present_key_modules": present_modules,
        "config_files_present": config_presence,
        "cron_markers_present_in": cron_marker_paths,
        "customizations": customizations,
        "public_tool_files": public_tools,
        "findings": [asdict(item) for item in findings],
        "summary": summary,
    }


def render_text(report: dict) -> str:
    lines = [
        f"Root: {report['root']}",
        f"Bitrix Framework detected: {'yes' if report['is_bitrix_framework'] else 'no'}",
        f"Bitrix24 markers detected: {'yes' if report['is_bitrix24_candidate'] else 'no'}",
        f"Main module version: {report['main_version'] or 'unresolved'}",
    ]
    versions = report["module_versions"]
    if versions:
        formatted = ", ".join(
            f"{name}={version or 'unresolved'}" for name, version in versions.items()
        )
        lines.append(f"Key module versions: {formatted}")
    custom = report["customizations"]
    lines.append(
        "Customizations: "
        f"local_modules={custom['local_modules']}, "
        f"component_namespaces={custom['local_component_namespaces']}, "
        f"templates={custom['local_templates']}, "
        f"local_php_interface={'yes' if custom['local_php_interface'] else 'no'}, "
        f"legacy_php_interface={'yes' if custom['legacy_php_interface'] else 'no'}"
    )
    if report["cron_markers_present_in"]:
        lines.append(
            "Cron/agent markers present in: "
            + ", ".join(report["cron_markers_present_in"])
        )
    summary = report["summary"]
    lines.append(
        f"Findings: errors={summary['errors']}, warnings={summary['warnings']}, info={summary['info']}"
    )
    for item in report["findings"]:
        lines.append(
            f"[{item['severity'].upper()}] {item['code']} {item['path']}: {item['message']}"
        )
    lines.append(
        "Note: this read-only structural inspection is not a security certification."
    )
    return "\n".join(lines)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Read-only structural inspection for Bitrix24 On-Premise."
    )
    parser.add_argument("root", type=Path, help="Portal/document-root directory")
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Return non-zero when any warning or error is found",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    if argv and argv[0] == "--article":
        from inspect_kb_article import main as inspect_article

        return inspect_article(argv[1:])
    args = parse_args(argv)
    if not args.root.exists() or not args.root.is_dir():
        print(f"error: directory does not exist: {args.root}", file=sys.stderr)
        return 2
    report = discover(args.root)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print(render_text(report))
    if report["summary"]["errors"]:
        return 1
    if args.strict and report["summary"]["warnings"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
