"""Result objects shared by the checks and the evidence writer."""

from dataclasses import dataclass, field


@dataclass
class CheckResult:
    """One control check.

    ``result`` is ``pass``, ``fail``, or ``error``. ``error`` means the
    API call could not be completed (for example access denied). It is not
    a control failure.
    """

    check_id: str
    title: str
    result: str
    statement: str
    observation: dict = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.result not in {"pass", "fail", "error"}:
            raise ValueError(f"unsupported result {self.result!r} for {self.check_id}")
