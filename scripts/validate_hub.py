#!/usr/bin/env python3
"""Structural and governance validator for AlessandroMoreira19/portfolio-2027-hub.

Ensures ROADMAP-2027.md, AGENTS.md, and all hub Markdown documents preserve
the non-negotiable rules, 12-month schedule integrity, status invariants,
and valid relative links throughout the 365-day 2027 execution cycle.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

EXPECTED_MONTHS: tuple[tuple[str, str], ...] = (
    ("01", "Janeiro"),
    ("02", "Fevereiro"),
    ("03", "Março"),
    ("04", "Abril"),
    ("05", "Maio"),
    ("06", "Junho"),
    ("07", "Julho"),
    ("08", "Agosto"),
    ("09", "Setembro"),
    ("10", "Outubro"),
    ("11", "Novembro"),
    ("12", "Dezembro"),
)

ALLOWED_STATUSES: frozenset[str] = frozenset({"Planejado", "Em andamento", "Concluído"})

EXPECTED_AUTHOR_EMAIL = "157928524+AlessandroMoreira19@users.noreply.github.com"
GITHUB_REPO_URL_PATTERN = re.compile(
    r"https://github\.com/AlessandroMoreira19/[A-Za-z0-9._-]+"
)
MARKDOWN_LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
FENCED_CODE_BLOCK_PATTERN = re.compile(r"```.*?```", re.DOTALL)

REQUIRED_ROADMAP_HEADINGS: tuple[str, ...] = (
    "## Matriz Anual dos 12 Projetos (2027)",
    "## Histórico de Progresso e Fases",
    "## Registro de Contingências e ADRs",
)

REQUIRED_AGENTS_SNIPPETS: tuple[str, ...] = (
    EXPECTED_AUTHOR_EMAIL,
    "America/Sao_Paulo",
    "## Regras Globais Inegociáveis",
    "### FASE 0",
    "### FASE 1",
    "### FASE 2",
    "### FASE 3",
    "### FASE 4",
    "## O que foi feito",
    "## Decisões técnicas",
    "## Como testar",
    "feat:",
    "test:",
    "docs:",
)


@dataclass(frozen=True)
class MonthRow:
    """Parsed representation of a single month entry in ROADMAP-2027.md."""

    number: str
    month: str
    project: str
    repository: str
    stack: str
    status: str
    summary: str


def parse_roadmap_table(roadmap_text: str) -> list[MonthRow]:
    """Extract the 12-month matrix rows from ROADMAP-2027.md."""
    rows: list[MonthRow] = []
    in_matrix_section = False

    for raw_line in roadmap_text.splitlines():
        line = raw_line.strip()
        if line.startswith("## Matriz Anual dos 12 Projetos"):
            in_matrix_section = True
            continue
        if in_matrix_section and line.startswith("## "):
            break
        if not in_matrix_section or not line.startswith("|"):
            continue

        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != 7:
            continue
        first_cell = cells[0]
        if first_cell == "#" or set(first_cell) <= {":", "-"}:
            continue

        rows.append(
            MonthRow(
                number=cells[0],
                month=cells[1],
                project=cells[2],
                repository=cells[3],
                stack=cells[4],
                status=cells[5],
                summary=cells[6],
            )
        )

    return rows


def validate_roadmap(roadmap_path: Path) -> list[str]:
    """Validate ROADMAP-2027.md structure, 12-month table, and status invariants."""
    errors: list[str] = []
    if not roadmap_path.is_file():
        return [f"Missing required file: {roadmap_path.name}"]

    content = roadmap_path.read_text(encoding="utf-8")

    for heading in REQUIRED_ROADMAP_HEADINGS:
        if heading not in content:
            errors.append(f"ROADMAP-2027.md is missing required heading: '{heading}'")

    rows = parse_roadmap_table(content)
    if len(rows) != len(EXPECTED_MONTHS):
        errors.append(
            f"ROADMAP-2027.md must contain exactly {len(EXPECTED_MONTHS)} monthly rows, "
            f"found {len(rows)}."
        )
        return errors

    for index, ((expected_num, expected_month), row) in enumerate(
        zip(EXPECTED_MONTHS, rows, strict=True), start=1
    ):
        if row.number != expected_num or row.month != expected_month:
            errors.append(
                f"Row {index} expected month '{expected_num} - {expected_month}', "
                f"found '{row.number} - {row.month}'."
            )

        if not row.project:
            errors.append(f"Month {expected_month} has an empty project title.")
        if not row.stack:
            errors.append(f"Month {expected_month} has an empty technical stack description.")
        if not row.summary:
            errors.append(f"Month {expected_month} has an empty delivery summary.")

        if row.status not in ALLOWED_STATUSES:
            allowed_display = ", ".join(sorted(ALLOWED_STATUSES))
            errors.append(
                f"Month {expected_month} has invalid status '{row.status}'. "
                f"Allowed values: {allowed_display}."
            )
            continue

        if row.status == "Planejado":
            if row.repository != "-":
                errors.append(
                    f"Month {expected_month} is 'Planejado' and must keep repository as '-', "
                    f"found '{row.repository}'."
                )
        else:
            if not GITHUB_REPO_URL_PATTERN.search(row.repository):
                errors.append(
                    f"Month {expected_month} with status '{row.status}' must reference a valid "
                    f"https://github.com/AlessandroMoreira19/<repo> URL in Repositório."
                )

    return errors


def validate_agents_protocol(agents_path: Path) -> list[str]:
    """Validate AGENTS.md preserves all non-negotiable rules and phases."""
    errors: list[str] = []
    if not agents_path.is_file():
        return [f"Missing required file: {agents_path.name}"]

    content = agents_path.read_text(encoding="utf-8")

    for snippet in REQUIRED_AGENTS_SNIPPETS:
        if snippet not in content:
            errors.append(f"AGENTS.md is missing mandatory governance element: '{snippet}'")

    return errors


def validate_relative_markdown_links(root: Path) -> list[str]:
    """Ensure all relative file links across Markdown files resolve on disk."""
    errors: list[str] = []
    for md_file in sorted(root.rglob("*.md")):
        if ".git" in md_file.parts:
            continue
        raw_content = md_file.read_text(encoding="utf-8")
        content_without_fences = FENCED_CODE_BLOCK_PATTERN.sub("", raw_content)

        for target in MARKDOWN_LINK_PATTERN.findall(content_without_fences):
            cleaned = target.strip().split()[0]
            if cleaned.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = cleaned.split("#", maxsplit=1)[0]
            if not path_part:
                continue
            resolved = (md_file.parent / path_part).resolve()
            if not resolved.exists():
                rel_source = md_file.relative_to(root)
                errors.append(
                    f"Broken relative link in {rel_source}: '{target}' does not exist."
                )

    return errors


REQUIRED_ADR_SECTIONS: tuple[str, ...] = (
    "# ADR-",
    "- **Status:**",
    "- **Data:**",
    "## 1. Contexto",
    "## 2. Decisão",
    "## 3. Consequências",
)
ADR_FILENAME_PATTERN = re.compile(r"^ADR-\d{4}-[a-z0-9-]+\.md$")


def validate_adrs(root: Path) -> list[str]:
    """Validate that all Architecture Decision Records follow required structure."""
    errors: list[str] = []
    adr_dir = root / "docs" / "adr"
    if not adr_dir.exists():
        return errors

    for adr_file in sorted(adr_dir.glob("*.md")):
        if not ADR_FILENAME_PATTERN.match(adr_file.name):
            errors.append(
                f"ADR filename '{adr_file.name}' does not match pattern "
                "'ADR-XXXX-kebab-case.md'."
            )
            continue

        content = adr_file.read_text(encoding="utf-8")
        for section in REQUIRED_ADR_SECTIONS:
            if section not in content:
                errors.append(
                    f"ADR '{adr_file.name}' is missing mandatory section: '{section}'"
                )

    return errors


def validate_hub(root: Path) -> list[str]:
    """Run all hub structural and governance validations against root."""
    errors: list[str] = []
    errors.extend(validate_roadmap(root / "ROADMAP-2027.md"))
    errors.extend(validate_agents_protocol(root / "AGENTS.md"))
    errors.extend(validate_relative_markdown_links(root))
    errors.extend(validate_adrs(root))
    return errors


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for validating portfolio-2027-hub."""
    parser = argparse.ArgumentParser(
        description="Validate ROADMAP-2027.md, AGENTS.md, and Markdown integrity."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Path to the portfolio-2027-hub repository root.",
    )
    args = parser.parse_args(argv)

    root = args.root.resolve()
    errors = validate_hub(root)
    if errors:
        for err in errors:
            print(f"[ERROR] {err}", file=sys.stderr)
        return 1

    print(f"[OK] portfolio-2027-hub validation passed at {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
