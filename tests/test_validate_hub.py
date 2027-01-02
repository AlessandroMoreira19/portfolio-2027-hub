"""Unit and integration tests for scripts/validate_hub.py."""

from __future__ import annotations

import io
import shutil
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from scripts import validate_hub

REPO_ROOT = Path(__file__).resolve().parent.parent


class ValidateHubTestCase(unittest.TestCase):
    """Covers live hub integrity and edge-case validation rules."""

    def setUp(self) -> None:
        self._tmp_dir = tempfile.TemporaryDirectory()
        self.fixture_root = Path(self._tmp_dir.name)
        for filename in ("README.md", "ROADMAP-2027.md", "AGENTS.md"):
            shutil.copy2(REPO_ROOT / filename, self.fixture_root / filename)
        for folder in ("docs", "scripts", "tests"):
            src = REPO_ROOT / folder
            if src.exists():
                shutil.copytree(src, self.fixture_root / folder)

    def tearDown(self) -> None:
        self._tmp_dir.cleanup()

    def test_live_repository_passes_all_validations(self) -> None:
        errors = validate_hub.validate_hub(REPO_ROOT)
        self.assertEqual(errors, [])

    def test_fixture_copy_passes_validation(self) -> None:
        self.assertEqual(validate_hub.validate_hub(self.fixture_root), [])

    def test_missing_roadmap_or_agents_file_is_reported(self) -> None:
        (self.fixture_root / "ROADMAP-2027.md").unlink()
        (self.fixture_root / "AGENTS.md").unlink()
        errors = validate_hub.validate_hub(self.fixture_root)
        self.assertTrue(any("ROADMAP-2027.md" in err for err in errors))
        self.assertTrue(any("AGENTS.md" in err for err in errors))

    def test_missing_month_row_fails_validation(self) -> None:
        roadmap = self.fixture_root / "ROADMAP-2027.md"
        filtered = "\n".join(
            line
            for line in roadmap.read_text(encoding="utf-8").splitlines()
            if "| 10 | Outubro |" not in line
        )
        roadmap.write_text(filtered + "\n", encoding="utf-8")

        errors = validate_hub.validate_roadmap(roadmap)
        self.assertEqual(len(errors), 1)
        self.assertIn("must contain exactly 12 monthly rows, found 11", errors[0])

    def test_invalid_month_status_fails_validation(self) -> None:
        roadmap = self.fixture_root / "ROADMAP-2027.md"
        updated = roadmap.read_text(encoding="utf-8").replace(
            "| Planejado | Kickoff em 01/02/2027",
            "| Pausado | Kickoff em 01/02/2027",
            1,
        )
        roadmap.write_text(updated, encoding="utf-8")

        errors = validate_hub.validate_roadmap(roadmap)
        self.assertTrue(any("invalid status 'Pausado'" in err for err in errors))

    def test_in_progress_and_completed_require_valid_github_repo_link(self) -> None:
        roadmap = self.fixture_root / "ROADMAP-2027.md"
        original = roadmap.read_text(encoding="utf-8")
        feb_stack = (
            "Token Bucket / Sliding Window, processamento assíncrono, "
            "retentativas com backoff exponencial e cache em memória"
        )
        repo_md = "[distributed-rate-limiter-queue-2027](https://github.com/AlessandroMoreira19/distributed-rate-limiter-queue-2027)"

        without_repo = original.replace(
            f"| - | {feb_stack} | Planejado |",
            f"| - | {feb_stack} | Em andamento |",
            1,
        )
        roadmap.write_text(without_repo, encoding="utf-8")
        errors = validate_hub.validate_roadmap(roadmap)
        self.assertTrue(
            any("Month Fevereiro with status 'Em andamento'" in err for err in errors)
        )

        with_valid_repo = original.replace(
            f"| - | {feb_stack} | Planejado |",
            f"| {repo_md} | {feb_stack} | Em andamento |",
            1,
        )
        roadmap.write_text(with_valid_repo, encoding="utf-8")
        self.assertEqual(validate_hub.validate_roadmap(roadmap), [])

    def test_planned_month_cannot_prematurely_reference_active_repo(self) -> None:
        roadmap = self.fixture_root / "ROADMAP-2027.md"
        feb_prefix = "| 02 | Fevereiro | Rate Limiter e Fila de Jobs Distribuída |"
        repo_url = "https://github.com/AlessandroMoreira19/distributed-rate-limiter-queue-2027"
        premature = roadmap.read_text(encoding="utf-8").replace(
            f"{feb_prefix} - |",
            f"{feb_prefix} {repo_url} |",
            1,
        )
        roadmap.write_text(premature, encoding="utf-8")

        errors = validate_hub.validate_roadmap(roadmap)
        expected_msg = "Month Fevereiro is 'Planejado' and must keep repository as '-'"
        self.assertTrue(any(expected_msg in err for err in errors))

    def test_agents_missing_author_email_or_phase_fails(self) -> None:
        agents = self.fixture_root / "AGENTS.md"
        corrupted = (
            agents.read_text(encoding="utf-8")
            .replace(validate_hub.EXPECTED_AUTHOR_EMAIL, "wrong@example.com")
            .replace("### FASE 4", "### FASE FINAL")
        )
        agents.write_text(corrupted, encoding="utf-8")

        errors = validate_hub.validate_agents_protocol(agents)
        self.assertTrue(any(validate_hub.EXPECTED_AUTHOR_EMAIL in err for err in errors))
        self.assertTrue(any("### FASE 4" in err for err in errors))

    def test_broken_relative_markdown_link_is_detected(self) -> None:
        readme = self.fixture_root / "README.md"
        readme.write_text(
            "# Hub\n\nVeja [arquivo inexistente](./docs/NAO-EXISTE.md).\n",
            encoding="utf-8",
        )

        errors = validate_hub.validate_relative_markdown_links(self.fixture_root)
        self.assertEqual(len(errors), 1)
        self.assertIn("./docs/NAO-EXISTE.md", errors[0])

    def test_cli_main_returns_expected_exit_codes(self) -> None:
        stdout_buf = io.StringIO()
        with redirect_stdout(stdout_buf):
            exit_ok = validate_hub.main(["--root", str(self.fixture_root)])
        self.assertEqual(exit_ok, 0)
        self.assertIn("[OK]", stdout_buf.getvalue())

        (self.fixture_root / "AGENTS.md").unlink()
        stderr_buf = io.StringIO()
        with redirect_stderr(stderr_buf):
            exit_fail = validate_hub.main(["--root", str(self.fixture_root)])
        self.assertEqual(exit_fail, 1)
        self.assertIn("[ERROR]", stderr_buf.getvalue())


    def test_adrs_validation_passes_on_live_repo(self) -> None:
        errors = validate_hub.validate_adrs(REPO_ROOT)
        self.assertEqual(errors, [])

    def test_adrs_validation_detects_invalid_filename(self) -> None:
        adr_dir = self.fixture_root / "docs" / "adr"
        adr_dir.mkdir(parents=True, exist_ok=True)
        bad_file = adr_dir / "bad-name.md"
        bad_file.write_text("# Invalid Name\n", encoding="utf-8")

        errors = validate_hub.validate_adrs(self.fixture_root)
        self.assertTrue(any("does not match pattern" in err for err in errors))

    def test_adrs_validation_detects_missing_mandatory_section(self) -> None:
        adr_dir = self.fixture_root / "docs" / "adr"
        adr_dir.mkdir(parents=True, exist_ok=True)
        bad_adr = adr_dir / "ADR-0002-test-incomplete.md"
        bad_adr.write_text(
            "# ADR-0002: Incomplete\n- **Status:** Aceito\n",
            encoding="utf-8",
        )

        errors = validate_hub.validate_adrs(self.fixture_root)
        self.assertTrue(
            any("missing mandatory section: '## 1. Contexto'" in err for err in errors)
        )


if __name__ == "__main__":
    unittest.main()
