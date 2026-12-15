"""Regression gate: stops a change that makes the model noticeably worse."""

MAX_DROP = 0.03  # 3 percentage points of macro-F1 (required by the assignment)


def gate(baseline: float, current: float, max_drop: float = MAX_DROP) -> bool:
    drop = round(baseline - current, 6)
    if drop > max_drop:
        return False
    return True
