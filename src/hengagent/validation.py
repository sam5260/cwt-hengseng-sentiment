"""Walk-forward validation with an embargo.

Every test timestamp is strictly after its training window. The train filter is
on the *label* timestamp (the bar whose close the target uses), not the feature
timestamp: a 23:30 row whose target is next session's 09:30 close is a future
label at 09:30 and must not be in that split's train set.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta

from .models import FeatureRow


@dataclass
class Split:
    train: list[int]
    test: list[int]
    test_ts: datetime


def walk_forward(
    rows: list[FeatureRow],
    *,
    min_train: int = 40,
    embargo_bars: int = 1,
    bar_minutes: int = 60,
) -> list[Split]:
    labeled = [index for index, row in enumerate(rows) if row.target_ret is not None]
    if not labeled:
        return []
    stamps = sorted({rows[index].ts for index in labeled})
    gap = timedelta(minutes=bar_minutes * max(0, embargo_bars))
    splits: list[Split] = []
    for stamp in stamps:
        cutoff = stamp - gap
        train = [
            index
            for index in labeled
            if rows[index].label_ts is not None and rows[index].label_ts <= cutoff
        ]
        if len(train) < min_train:
            continue
        test = [index for index in labeled if rows[index].ts == stamp]
        if not test:
            continue
        splits.append(Split(train=train, test=test, test_ts=stamp))
    return splits
