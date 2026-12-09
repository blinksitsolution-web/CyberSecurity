"""Synthetic compliance checks for the GRC portfolio.

The checks call AWS APIs through a boto3 session the caller supplies, and
GitHub branch-protection data through a small client. The command-line
entry point only builds synthetic accounts. It does not read ambient
cloud credentials.
"""

__version__ = "0.1.0"
