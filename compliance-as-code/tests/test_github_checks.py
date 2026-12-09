import json
import urllib.error

from compliance_checks.github_checks import (
    PROTECTED_BRANCH,
    check_branch_protection,
    check_required_reviews,
    fetch_branch_protection,
)

PARAMS = {"required_approving_reviews": 1}


def test_protected_branch_passes():
    protection = check_branch_protection(PROTECTED_BRANCH, repo="acme/app", branch="main")
    reviews = check_required_reviews(PROTECTED_BRANCH, PARAMS, repo="acme/app", branch="main")
    assert protection.result == "pass"
    assert reviews.result == "pass"


def test_missing_protection_fails_both_checks():
    assert check_branch_protection(None, repo="acme/app", branch="main").result == "fail"
    assert check_required_reviews(None, PARAMS, repo="acme/app", branch="main").result == "fail"


def test_force_push_and_zero_reviews_fail():
    protection = {
        "required_pull_request_reviews": {"required_approving_review_count": 0},
        "allow_force_pushes": {"enabled": True},
        "allow_deletions": {"enabled": False},
    }
    assert check_branch_protection(protection, repo="acme/app", branch="main").result == "fail"
    assert check_required_reviews(protection, PARAMS, repo="acme/app", branch="main").result == "fail"


def test_fetch_maps_404_to_none_and_does_not_use_the_network():
    seen = {}

    def urlopen(request, timeout):
        seen["url"] = request.full_url
        seen["timeout"] = timeout
        raise urllib.error.HTTPError(request.full_url, 404, "missing", hdrs=None, fp=None)

    result = fetch_branch_protection("acme/app", "main", token="test-token", urlopen=urlopen)
    assert result is None
    assert seen["url"] == "https://api.github.com/repos/acme/app/branches/main/protection"
    captured = {}

    class Response:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self):
            return json.dumps(PROTECTED_BRANCH).encode()

    def urlopen_ok(request, timeout):
        captured["header"] = request.get_header("Authorization")
        return Response()

    payload = fetch_branch_protection("acme/app", "main", token="test-token", urlopen=urlopen_ok)
    assert payload["allow_force_pushes"]["enabled"] is False
    assert captured["header"] == "Bearer test-token"
