"""Metric cards of the template (entry point `tysirai.metrics`) and their scorers."""

from __future__ import annotations

from typing import Any


def top2(protocol: Any, records: list[dict[str, Any]]) -> list[float | None]:
    """1 when the label is one of the two most probable classes, else 0; `None` without a
    prediction."""
    out: list[float | None] = []
    for r in records:
        p = r["prediction"]
        if p is None:
            out.append(None)
            continue
        best = sorted(range(len(p)), key=lambda k: p[k], reverse=True)[:2]
        out.append(float(r["label"] in best))
    return out
