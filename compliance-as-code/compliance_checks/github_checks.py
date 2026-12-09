"""GitHub branch-protection checks.

The decision functions take the protection document. ``fetch_branch_protection``
is the optional API client. Tests do not call api.github.com.
"""

import json
import urllib.error
import urllib.request

from compliance_checks.models import CheckResult


def fetch_branch_protection(
    repo: str,
    branch: str,
    *,
    token: str,
    urlopen=urllib.request.urlopen,
    base_url: str = "https://api.github.com",
) -> dict | None:
    """Return the branch-protection object, or ``None`` when GitHub answers 404."""
    url = f"{base_url}/repos/{repo}/branches/{branch}/protection"
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "User-Agent": "grc-portfolio-compliance-checks",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    try:
        with urlopen(request, timeout=20) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise


def _enabled(section: dict | None) -> bool:
    return bool(section and section.get("enabled"))


def check_branch_protection(protection: dict | None, *, repo: str, branch: str) -> CheckResult:
    check_id = "github.branch.protection"
    title = "Default branch protection blocks force-pushes and deletion"
    observation = {"repository": repo, "branch": branch, "protection_present": protection is not None}
    if protection is None:
        return CheckResult(
            check_id=check_id,
            title=title,
            result="fail",
            statement=f"{repo} has no branch protection on {branch}.",
            observation=observation,
        )
    force = _enabled(protection.get("allow_force_pushes"))
    delete = _enabled(protection.get("allow_deletions"))
    observation["allow_force_pushes"] = force
    observation["allow_deletions"] = delete
    if force or delete:
        return CheckResult(
            check_id=check_id,
            title=title,
            result="fail",
            statement="Branch protection allows force-pushes or branch deletion.",
            observation=observation,
        )
    return CheckResult(
        check_id=check_id,
        title=title,
        result="pass",
        statement="Branch protection is present and blocks force-pushes and deletion.",
        observation=observation,
    )


def check_required_reviews(protection: dict | None, parameters: dict, *, repo: str, branch: str) -> CheckResult:
    check_id = "github.branch.required_reviews"
    title = "Default branch requires a pull-request review"
    required = int(parameters["required_approving_reviews"])
    reviews = (protection or {}).get("required_pull_request_reviews") or {}
    count = int(reviews.get("required_approving_review_count") or 0)
    observation = {
        "repository": repo,
        "branch": branch,
        "required_approving_review_count": count,
        "minimum": required,
    }
    if protection is None or count < required:
        return CheckResult(
            check_id=check_id,
            title=title,
            result="fail",
            statement=f"{branch} does not require at least {required} approving review.",
            observation=observation,
        )
    return CheckResult(
        check_id=check_id,
        title=title,
        result="pass",
        statement=f"{branch} requires at least {required} approving review.",
        observation=observation,
    )


def run_github_checks(protection: dict | None, parameters: dict, *, repo: str, branch: str) -> list[CheckResult]:
    return [
        check_branch_protection(protection, repo=repo, branch=branch),
        check_required_reviews(protection, parameters, repo=repo, branch=branch),
    ]


PROTECTED_BRANCH = {
    "required_pull_request_reviews": {"required_approving_review_count": 1},
    "allow_force_pushes": {"enabled": False},
    "allow_deletions": {"enabled": False},
}
