"""Write a synthetic evidence bundle. Does not use ambient cloud credentials."""

import argparse
import json
from pathlib import Path

from compliance_checks.evidence import verify_bundle
from compliance_checks.runner import run_profile


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Run the portfolio compliance checks against a synthetic account "
            "and write JSON evidence. This command does not call AWS or GitHub."
        )
    )
    parser.add_argument(
        "--profile",
        required=True,
        choices=["illustration", "gaps"],
        help="illustration shows a passing shape; gaps matches the SikaStack scenario.",
    )
    parser.add_argument("--output", required=True, type=Path, help="Where to write the JSON bundle.")
    args = parser.parse_args(argv)
    document = run_profile(args.profile)
    verify_bundle(document)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
    counts = {"pass": 0, "fail": 0, "error": 0}
    for check in document["checks"]:
        counts[check["result"]] += 1
    print(
        f"wrote {args.output} profile={args.profile} "
        f"pass={counts['pass']} fail={counts['fail']} error={counts['error']} "
        f"bundle_sha256={document['bundle_sha256']}"
    )
    return 0
