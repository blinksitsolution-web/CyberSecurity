"""JSON evidence with a timestamp and SHA-256 hashes."""

import hashlib
import json
from datetime import datetime, timezone

from compliance_checks.models import CheckResult

SCHEMA = "grc-portfolio.evidence.v1"


def utc_timestamp(moment: datetime | None = None) -> str:
    current = moment or datetime.now(timezone.utc)
    if current.tzinfo is None:
        current = current.replace(tzinfo=timezone.utc)
    return current.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def canonical_bytes(payload: object) -> bytes:
    """Stable JSON encoding. Key order does not change the hash."""
    return json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")


def sha256_hex(payload: object) -> str:
    return hashlib.sha256(canonical_bytes(payload)).hexdigest()


def build_evidence(
    results: list[CheckResult],
    *,
    generated_at: str,
    scope: dict,
    mappings: dict[str, dict],
    generator: str,
) -> dict:
    """Build an evidence bundle.

    Each check carries the SHA-256 of its observation. The bundle carries
    the SHA-256 of the document with ``bundle_sha256`` removed, so a later
    reader can recompute it.
    """
    checks = []
    for result in results:
        mapping = mappings[result.check_id]
        observation = dict(result.observation)
        check = {
            "check_id": result.check_id,
            "title": result.title,
            "result": result.result,
            "statement": result.statement,
            "evaluated_at": generated_at,
            "observation": observation,
            "observation_sha256": sha256_hex(observation),
            "mapping": {
                "act843": list(mapping["act843"]),
                "iso27001_2022": list(mapping["iso27001"]),
                "soc2_2017_tsc": list(mapping["soc2"]),
                "related_policy_controls": list(mapping.get("related_policy_controls", [])),
            },
        }
        checks.append(check)
    document = {
        "schema": SCHEMA,
        "generated_at": generated_at,
        "generator": generator,
        "scope": scope,
        "checks": checks,
    }
    document["bundle_sha256"] = sha256_hex(
        {key: value for key, value in document.items() if key != "bundle_sha256"}
    )
    return document


def verify_bundle(document: dict) -> None:
    """Raise ``ValueError`` when a stored hash does not match."""
    for check in document["checks"]:
        expected = sha256_hex(check["observation"])
        if check["observation_sha256"] != expected:
            raise ValueError(f"observation hash mismatch for {check['check_id']}")
    stated = document.get("bundle_sha256")
    recomputed = sha256_hex(
        {key: value for key, value in document.items() if key != "bundle_sha256"}
    )
    if stated != recomputed:
        raise ValueError("bundle_sha256 does not match the document")
