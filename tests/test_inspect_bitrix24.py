from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = (
    ROOT
    / "skills"
    / "bitrix24-on-premise"
    / "scripts"
    / "inspect_bitrix24.py"
)
SPEC = importlib.util.spec_from_file_location("inspect_bitrix24", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def write_module(root: Path, name: str, version: str) -> None:
    if name == "main":
        path = root / "bitrix" / "modules" / name / "include" / "version.php"
        path.parent.mkdir(parents=True)
        path.write_text(
            f'<?php define("SM_VERSION", "{version}");', encoding="utf-8"
        )
    else:
        path = root / "bitrix" / "modules" / name / "install" / "version.php"
        path.parent.mkdir(parents=True)
        path.write_text(
            f'<?php $arModuleVersion = array("VERSION" => "{version}");',
            encoding="utf-8",
        )


class InspectBitrix24Tests(unittest.TestCase):
    def test_detects_versions_customizations_and_risks(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_module(root, "main", "25.100.300")
            write_module(root, "intranet", "25.0.0")
            write_module(root, "crm", "25.200.0")
            write_module(root, "rest", "25.100.0")
            (root / "local" / "modules" / "acme.demo").mkdir(parents=True)
            (root / "local" / "components" / "acme" / "demo").mkdir(
                parents=True
            )
            (root / "local" / "templates" / "portal").mkdir(parents=True)
            (root / "local" / "php_interface").mkdir(parents=True)
            settings = root / "bitrix" / ".settings.php"
            settings.write_text("<?php return ['debug' => true];", encoding="utf-8")
            (root / "bitrixsetup.php").write_text("<?php", encoding="utf-8")

            report = MODULE.discover(root)

            self.assertTrue(report["is_bitrix_framework"])
            self.assertTrue(report["is_bitrix24_candidate"])
            self.assertEqual(report["main_version"], "25.100.300")
            self.assertEqual(report["module_versions"]["crm"], "25.200.0")
            self.assertEqual(report["customizations"]["local_modules"], 1)
            self.assertEqual(
                report["customizations"]["local_component_namespaces"], 1
            )
            codes = {item["code"] for item in report["findings"]}
            self.assertIn("debug-enabled-marker", codes)
            self.assertIn("public-administration-tool-present", codes)

    def test_clean_minimal_box_candidate(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_module(root, "main", "25.0.0")
            write_module(root, "intranet", "25.0.0")
            report = MODULE.discover(root)
            self.assertTrue(report["is_bitrix24_candidate"])
            self.assertEqual(report["summary"]["errors"], 0)
            self.assertEqual(report["summary"]["warnings"], 0)

    def test_non_bitrix_root_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            report = MODULE.discover(Path(temp))
            self.assertFalse(report["is_bitrix_framework"])
            self.assertEqual(report["summary"]["errors"], 1)

    def test_json_cli_does_not_emit_config_values(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_module(root, "main", "25.0.0")
            write_module(root, "intranet", "25.0.0")
            settings = root / "bitrix" / ".settings.php"
            settings.write_text(
                "<?php return ['connections' => ['value' => ['password' => 'do-not-print']]];",
                encoding="utf-8",
            )
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(root), "--json"],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertTrue(payload["is_bitrix24_candidate"])
            self.assertNotIn("do-not-print", result.stdout)
            self.assertTrue(payload["config_files_present"]["settings"])


if __name__ == "__main__":
    unittest.main()
