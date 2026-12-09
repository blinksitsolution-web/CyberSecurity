"""Write a synthetic evidence bundle. Does not use ambient cloud credentials."""

import argparse
import json
import sys
from pathlib import Path

from compliance_checks.evidence import verify_bundle
from compliance_checks.runner import run_profile


class OutputPathError(ValueError):
    """The requested output path is not a file inside the working directory."""


def confined_output(file_path: Path) -> Path:
    """Resolve an output path and keep it inside the working directory.

    Relative paths are resolved from the current directory. A path that
    escapes that directory, including through ``..`` or a symlink, is refused.
    """
    target_path = Path(file_path)
    resolved_path = target_path.resolve()
    root = Path.cwd().resolve()
    if resolved_path == root or root in resolved_path.parents:
        if resolved_path == root:
            raise OutputPathError("output path must be a file inside the working directory")
        return resolved_path
    raise OutputPathError(f"output path must stay inside {root}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Run the portfolio compliance checks against a synthetic account "
            "and write JSON evidence. This command does not call AWS or GitHub. "
            "The output path must resolve to a file inside the current directory."
        )
    )
    parser.add_argument(
        "--profile",
        required=True,
        choices=["illustration", "gaps"],
        help="illustration shows a passing shape; gaps matches the SikaStack scenario.",
    )
    parser.add_argument(
        "--output",
        required=True,
        type=Path,
        help="JSON file to write, inside the current directory.",
    )
    args = parser.parse_args(argv)
    try:
        output = confined_output(args.output)
    except OutputPathError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    document = run_profile(args.profile)
    verify_bundle(document)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
    counts = {"pass": 0, "fail": 0, "error": 0}
    for check in document["checks"]:
        counts[check["result"]] += 1
    print(
        f"wrote {output} profile={args.profile} "
        f"pass={counts['pass']} fail={counts['fail']} error={counts['error']} "
        f"bundle_sha256={document['bundle_sha256']}"
    )
    return 0
