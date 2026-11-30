#!/usr/bin/env python3
"""Validate the public Bitrix24 On-Premise skill and repository hygiene."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse


NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")
URL_RE = re.compile(r"https?://[^\s)>]+")
SECRET_PATTERNS = (
    re.compile(
        r"(?i)(access[_-]?token|api[_-]?key|client[_-]?secret|password|passwd|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_./+-]{24,}"
    ),
    re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----"),
    re.compile(r"https://[^\s/]+/rest/[0-9]+/[A-Za-z0-9_-]{16,}/?"),
)
FORBIDDEN_PARTS = {
    "__pycache__",
    "backups",
    "browser-profile",
    "cookies",
    "customer-data",
    "database-dumps",
    "private-support",
    "production-data",
    "runtime",
    "uploads",
}
ALLOWED_TEXT_SUFFIXES = {
    ".gitattributes",
    ".gitignore",
    ".json",
    ".md",
    ".py",
    ".txt",
    ".yaml",
    ".yml",
    "license",
}
OFFICIAL_SOURCE_HOSTS = {
    "apidocs.bitrix24.ru",
    "dev.1c-bitrix.ru",
    "helpdesk.bitrix24.ru",
    "github.com",
}


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter is not closed")
    result: dict[str, str] = {}
    for raw_line in text[4:end].splitlines():
        if not raw_line.strip() or raw_line.startswith((" ", "\t")):
            continue
        if ":" not in raw_line:
            raise ValueError(f"invalid frontmatter line: {raw_line}")
        key, value = raw_line.split(":", 1)
        result[key.strip()] = value.strip().strip("\"'")
    return result


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"missing {skill_file}"]
    text = skill_file.read_text(encoding="utf-8")
    try:
        metadata = parse_frontmatter(text)
    except ValueError as exc:
        return [str(exc)]

    if set(metadata) != {"name", "description"}:
        errors.append("SKILL.md frontmatter may contain only name and description")
    name = metadata.get("name", "")
    description = metadata.get("description", "")
    if not NAME_RE.fullmatch(name):
        errors.append("name must be 1-64 lowercase letters, digits, or hyphens")
    if name != skill_dir.name:
        errors.append("frontmatter name must match the skill directory")
    if not description or len(description) > 1024:
        errors.append("description is required and must be at most 1024 characters")
    if len(text.splitlines()) > 500:
        errors.append("SKILL.md must stay under 500 lines")
    if len(text.split()) > 5_000:
        errors.append("SKILL.md must stay under 5,000 words")

    lower_description = description.lower()
    required_terms = (
        "bitrix24",
        "on-premise",
        "bitrix framework",
        "d7",
        "rest",
        "administ",
        "security",
        "open lines",
        "online chat",
        "publicly available official",
    )
    missing_terms = [term for term in required_terms if term not in lower_description]
    if missing_terms:
        errors.append(
            "description missing discovery/source terms: " + ", ".join(missing_terms)
        )

    required_resources = {
        "agents/openai.yaml",
        "references/administration-and-operations.md",
        "references/architecture-and-development.md",
        "references/crm-admin-and-site-integrations.md",
        "references/official-sources.md",
        "references/rest-and-integrations.md",
        "references/security-and-release.md",
        "scripts/inspect_bitrix24.py",
        "scripts/inspect_kb_article.py",
        "references/knowledge-base-articles.md",
    }
    for item in sorted(required_resources):
        if not (skill_dir / item).is_file():
            errors.append(f"missing skill resource: {item}")

    links = re.findall(r"\[[^\]]+\]\(([^)]+)\)", text)
    for link in links:
        if "://" in link or link.startswith("#"):
            continue
        target = (skill_dir / link).resolve()
        try:
            target.relative_to(skill_dir.resolve())
        except ValueError:
            errors.append(f"reference escapes skill directory: {link}")
            continue
        if not target.exists():
            errors.append(f"missing referenced file: {link}")

    openai_yaml = skill_dir / "agents" / "openai.yaml"
    if openai_yaml.is_file():
        yaml_text = openai_yaml.read_text(encoding="utf-8")
        if "$bitrix24-on-premise" not in yaml_text:
            errors.append(
                "agents/openai.yaml default prompt must name $bitrix24-on-premise"
            )

    sources_path = skill_dir / "references" / "official-sources.md"
    if sources_path.is_file():
        sources = sources_path.read_text(encoding="utf-8")
        required_source_markers = (
            "publicly accessible official",
            "https://dev.1c-bitrix.ru/api_d7/",
            "https://dev.1c-bitrix.ru/api_help/",
            "https://apidocs.bitrix24.ru/",
            "https://github.com/bitrix-tools/b24-rest-docs",
            "Bitrix24 product source",
            "private support",
        )
        for marker in required_source_markers:
            if marker not in sources:
                errors.append(f"official source map missing marker: {marker}")
        for url in URL_RE.findall(sources):
            parsed = urlparse(url.rstrip(".,"))
            if parsed.scheme != "https":
                errors.append(f"official source must use HTTPS: {url}")
            if parsed.netloc not in OFFICIAL_SOURCE_HOSTS:
                errors.append(f"non-official host in source map: {parsed.netloc}")
            if parsed.netloc == "github.com" and not parsed.path.startswith(
                "/bitrix-tools/"
            ):
                errors.append(f"non-official GitHub organization in source map: {url}")

    inspector = skill_dir / "scripts" / "inspect_bitrix24.py"
    if inspector.is_file():
        inspector_text = inspector.read_text(encoding="utf-8")
        forbidden_mutators = (
            ".write_text(",
            ".write_bytes(",
            ".unlink(",
            "shutil.rmtree(",
            "os.remove(",
            "os.rename(",
        )
        for marker in forbidden_mutators:
            if marker in inspector_text:
                errors.append(f"read-only inspector contains mutator: {marker}")
        if "read_bytes()" not in inspector_text:
            errors.append("inspector should use bounded read-only file inspection")

    crm_playbook = skill_dir / "references" / "crm-admin-and-site-integrations.md"
    if crm_playbook.is_file():
        playbook_text = crm_playbook.read_text(encoding="utf-8")
        required_playbook_markers = (
            "Remote administered box",
            "Calculate effective CRM permissions",
            "Connect a website lead form",
            "Route leads to a contact center",
            "Create an Open Line and online-chat widget",
            "profile-qualified",
            "target-user behavior",
            "Write an operational handoff",
        )
        for marker in required_playbook_markers:
            if marker not in playbook_text:
                errors.append(f"CRM operational playbook missing marker: {marker}")

    for path in skill_dir.rglob("*"):
        if path.is_dir() or "__pycache__" in path.parts:
            continue
        relative = path.relative_to(skill_dir)
        if path.name.lower() == "readme.md":
            errors.append("README.md must not be placed inside the skill directory")
        if any(part.lower() in FORBIDDEN_PARTS for part in relative.parts):
            errors.append(f"forbidden runtime path in skill: {relative}")
        if path.suffix.lower() == ".md" and len(path.read_text(encoding="utf-8").splitlines()) > 500:
            errors.append(f"reference exceeds 500 lines: {relative}")
    return errors


def validate_repository(root: Path) -> list[str]:
    errors: list[str] = []
    config_path = root / "skills.sh.json"
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"invalid skills.sh.json: {exc}")
    else:
        groups = config.get("groupings")
        if not isinstance(groups, list) or not groups:
            errors.append("skills.sh.json must contain at least one grouping")
        elif "bitrix24-on-premise" not in groups[0].get("skills", []):
            errors.append("skills.sh.json must list bitrix24-on-premise")

    required = (
        "README.md",
        "LICENSE",
        "SECURITY.md",
        "CONTRIBUTING.md",
        "CHANGELOG.md",
        "docs/documentation-coverage.md",
        ".github/workflows/validate.yml",
    )
    for item in required:
        if not (root / item).is_file():
            errors.append(f"missing repository file: {item}")

    readme = root / "README.md"
    if readme.is_file():
        readme_text = readme.read_text(encoding="utf-8")
        for marker in (
            "exclusively from publicly available official",
            "does **not** copy or bundle",
            "not affiliated with",
            "npx --yes skills add rdsolod-ui/bitrix24-on-premise-skill",
        ):
            if marker not in readme_text:
                errors.append(f"README missing public-source/release marker: {marker}")

    for path in root.rglob("*"):
        if path.is_dir() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        relative = path.relative_to(root)
        if any(part.lower() in FORBIDDEN_PARTS for part in relative.parts):
            errors.append(f"forbidden public path: {relative}")
        suffix = path.suffix.lower() or path.name.lower()
        if suffix not in ALLOWED_TEXT_SUFFIXES:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"non-UTF-8 text file: {relative}")
            continue
        if chr(0xFFFD) in content:
            errors.append(f"mojibake replacement character in {relative}")
        for pattern in SECRET_PATTERNS:
            if pattern.search(content):
                errors.append(f"possible secret in {relative}")
                break
    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: validate_skill.py PATH_TO_SKILL", file=sys.stderr)
        return 2
    skill_dir = Path(argv[1]).resolve()
    root = skill_dir.parents[1]
    errors = validate_skill(skill_dir) + validate_repository(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"Skill and repository are valid: {skill_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
