"""Write the CSV files and the markdown table from crosswalk.yaml."""

import csv
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "crosswalk.yaml"
MARKDOWN = ROOT / "act843-iso27001-soc2.md"
OBLIGATIONS = ROOT / "obligations.csv"
POLICIES = ROOT / "policy-controls.csv"
CHECKS = ROOT / "automated-checks.csv"


def load() -> dict:
    with SOURCE.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def _join(values: list | None) -> str:
    return "; ".join(values or [])


def _cell(value: str) -> str:
    return (value or "").replace("|", "/").replace("\n", " ").strip()


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def obligation_rows(data: dict) -> list[dict]:
    rows = []
    for item in data["obligations"]:
        rows.append(
            {
                "id": item["id"],
                "act_section": item["section"],
                "title": item["title"],
                "summary": " ".join(item["summary"].split()),
                "verification": item["verification"],
                "iso27001_2022": _join(item["iso27001"]),
                "soc2_2017_tsc": _join(item["soc2"]),
                "automated_checks": _join(item.get("automated_checks")),
                "notes": " ".join((item.get("notes") or "").split()),
            }
        )
    return rows


def policy_rows(data: dict) -> list[dict]:
    rows = []
    for item in data["policy_controls"]:
        rows.append(
            {
                "id": item["id"],
                "document": item["document"],
                "version": item["version"],
                "audit_id": item.get("audit_id", ""),
                "policy_sections": item["policy_sections"],
                "title": item["title"],
                "summary": " ".join(item["summary"].split()),
                "act843": _join(item["act843"]),
                "act843_applicability": item.get("act843_applicability", ""),
                "iso27001_2022": _join(item["iso27001"]),
                "soc2_2017_tsc": _join(item["soc2"]),
                "notes": " ".join((item.get("notes") or "").split()),
            }
        )
    return rows


def check_rows(data: dict) -> list[dict]:
    rows = []
    for item in data["automated_checks"]:
        rows.append(
            {
                "id": item["id"],
                "title": item["title"],
                "system": item["system"],
                "pass_rule": " ".join(item["pass_rule"].split()),
                "act843": _join(item["act843"]),
                "iso27001_2022": _join(item["iso27001"]),
                "soc2_2017_tsc": _join(item["soc2"]),
                "related_policy_controls": _join(item.get("related_policy_controls")),
                "notes": " ".join((item.get("notes") or "").split()),
            }
        )
    return rows


def render_markdown(data: dict) -> str:
    meta = data["meta"]
    lines = [
        "# Act 843, ISO/IEC 27001:2022, and SOC 2 crosswalk",
        "",
        "Portfolio working paper by James Ackah-Blay. It maps key duties in Ghana's",
        "Data Protection Act, 2012 (Act 843) to ISO/IEC 27001:2022 Annex A and the",
        "2017 Trust Services Criteria, then places the draft capstone policies and",
        "the automated checks on the same map.",
        "",
        "This is not legal advice, not a Statement of Applicability, and not an",
        "audit opinion. Section numbers were read from the GhanaLII text of Act 843",
        "as at 18 May 2012. Sections 17 and 28 to 31 were also visible in the Data",
        "Protection Commission's public PDF. Confirm the text against the Gazette",
        "before using a section number with a customer.",
        "",
        "The eight principles are listed together in section 17. They are not",
        "sections 17 to 24. Section 23 is the duty to make the data subject aware",
        "of the purpose of collection. Section 28 is security measures. Section 31",
        "is notification of a security compromise. The text read for section 31(2)",
        "says notification is made as soon as reasonably practicable. It does not",
        "state a 72-hour period.",
        "",
        f"Status: {meta['status']}",
        "",
        "## Obligations",
        "",
        "| ID | Section | Duty | ISO/IEC 27001:2022 | SOC 2 TSC 2017 | Checks |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for item in data["obligations"]:
        lines.append(
            "| {id} | {section} | {title} | {iso} | {soc} | {checks} |".format(
                id=item["id"],
                section=_cell(str(item["section"])),
                title=_cell(item["title"]),
                iso=_cell(_join(item["iso27001"])),
                soc=_cell(_join(item["soc2"])),
                checks=_cell(_join(item.get("automated_checks")) or "—"),
            )
        )
    lines.extend(
        [
            "",
            "Full sentences, verification status, and cautions are in",
            "[obligations.csv](obligations.csv). The source rows are in",
            "[crosswalk.yaml](crosswalk.yaml).",
            "",
            "## Capstone policy controls",
            "",
            "YYC-ACP-001 and YYC-FIN-002 are draft version 0.9. They are not",
            "effective. Act 843 is cited only where the control is the kind of",
            "safeguard the section describes, and only if the records are personal",
            "data. The AWS and GitHub checks do not test Microsoft 365 or the",
            "Adverse Platform.",
            "",
            "| ID | Policy | Sections | Duty | Act 843 | ISO/IEC 27001:2022 | SOC 2 |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    for item in data["policy_controls"]:
        lines.append(
            "| {id} | {document} | {sections} | {title} | {act} | {iso} | {soc} |".format(
                id=item["id"],
                document=item["document"],
                sections=_cell(item["policy_sections"]),
                title=_cell(item["title"]),
                act=_cell(_join(item["act843"])),
                iso=_cell(_join(item["iso27001"])),
                soc=_cell(_join(item["soc2"])),
            )
        )
    lines.extend(
        [
            "",
            "## Automated checks",
            "",
            "Pass rules are the criteria the Python module evaluates. Thresholds",
            "live in `check_parameters` in the YAML file.",
            "",
            "| Check | System | Pass rule | Act 843 | ISO/IEC 27001:2022 | SOC 2 |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
    )
    for item in data["automated_checks"]:
        lines.append(
            "| {id} | {system} | {rule} | {act} | {iso} | {soc} |".format(
                id=item["id"],
                system=item["system"],
                rule=_cell(" ".join(item["pass_rule"].split())),
                act=_cell(_join(item["act843"])),
                iso=_cell(_join(item["iso27001"])),
                soc=_cell(_join(item["soc2"])),
            )
        )
    lines.append("")
    return "\n".join(lines)


def render(data: dict | None = None) -> dict[str, str]:
    loaded = data or load()
    documents = {
        "markdown": render_markdown(loaded),
        "obligations": obligation_rows(loaded),
        "policies": policy_rows(loaded),
        "checks": check_rows(loaded),
    }
    return documents


def write_outputs() -> None:
    data = load()
    documents = render(data)
    MARKDOWN.write_text(documents["markdown"], encoding="utf-8")
    write_csv(
        OBLIGATIONS,
        [
            "id",
            "act_section",
            "title",
            "summary",
            "verification",
            "iso27001_2022",
            "soc2_2017_tsc",
            "automated_checks",
            "notes",
        ],
        documents["obligations"],
    )
    write_csv(
        POLICIES,
        [
            "id",
            "document",
            "version",
            "audit_id",
            "policy_sections",
            "title",
            "summary",
            "act843",
            "act843_applicability",
            "iso27001_2022",
            "soc2_2017_tsc",
            "notes",
        ],
        documents["policies"],
    )
    write_csv(
        CHECKS,
        [
            "id",
            "title",
            "system",
            "pass_rule",
            "act843",
            "iso27001_2022",
            "soc2_2017_tsc",
            "related_policy_controls",
            "notes",
        ],
        documents["checks"],
    )


if __name__ == "__main__":
    write_outputs()
