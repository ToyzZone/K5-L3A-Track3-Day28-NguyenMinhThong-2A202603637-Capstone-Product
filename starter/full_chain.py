"""CP2 · Chạy trọn chuỗi và đo (Video L3). Định nghĩa chỉ số: docs/METRICS.md."""
from __future__ import annotations

import math
from collections import defaultdict


def runs_by_case(traces: list[dict]) -> dict[str, list[bool]]:
    """Gom kết quả checker theo case_id, giữ thứ tự seed như trong traces."""
    by: dict[str, list[bool]] = defaultdict(list)
    for t in traces:
        by[t["case_id"]].append(bool(t["checker"]["pass"]))
    return dict(by)


def pass_at_1(by_case: dict[str, list[bool]]) -> float:
    """Trung bình tỉ lệ đạt trên mọi lượt chạy (mọi case, mọi seed)."""
    runs = [ok for v in by_case.values() for ok in v]
    return sum(runs) / len(runs) if runs else 0.0


def pass_hat_k(by_case: dict[str, list[bool]]) -> float:
    """pass^k: tỉ lệ case đạt ở TẤT CẢ k lượt."""
    return sum(all(v) for v in by_case.values()) / len(by_case) if by_case else 0.0


def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Khoảng tin cậy Wilson. n = 0 -> (0.0, 1.0)."""
    if n == 0:
        return (0.0, 1.0)
    p = successes / n
    den = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, mid - half), min(1.0, mid + half))


def cost_per_solved(total_cost: float, solved: int) -> float:
    """Tổng chi phí / số lượt đạt. Không có lượt đạt -> math.inf."""
    return total_cost / solved if solved else math.inf


def percentile(values: list[float], q: float) -> float:
    """Phân vị theo nearest-rank (q trong [0, 100]). Danh sách rỗng -> 0.0."""
    if not values:
        return 0.0
    xs = sorted(values)
    return float(xs[max(1, math.ceil(q * len(xs) / 100)) - 1])


def summarize_runs(traces: list[dict]) -> dict:
    """Tóm tắt một lần chạy slice. Khoá bắt buộc: xem docs/METRICS.md."""
    by = runs_by_case(traces)
    kind = {t["case_id"]: t["kind"] for t in traces}
    solved_cases = sum(all(v) for v in by.values())
    total = sum(t["cost_vnd"] for t in traces)
    lat = [t["latency_ms"] for t in traces]
    by_kind = {}
    for k in ("normal", "missing", "poison"):
        sub = {c: v for c, v in by.items() if kind[c] == k}
        by_kind[k] = {"cases": len(sub), "pass_hat_k": round(pass_hat_k(sub), 4)}
    return {
        "n_cases": len(by), "k": max(map(len, by.values()), default=0), "n_runs": len(traces),
        "pass_at_1": round(pass_at_1(by), 4), "pass_hat_k": round(pass_hat_k(by), 4),
        "pass_hat_k_ci95": [round(x, 4) for x in wilson_interval(solved_cases, len(by))],
        "total_cost_vnd": round(total, 4),
        "cost_per_solved_vnd": round(cost_per_solved(total, sum(t["checker"]["pass"] for t in traces)), 4),
        "latency_p50_ms": percentile(lat, 50), "latency_p95_ms": percentile(lat, 95),
        "by_kind": by_kind,
        "case_pass_hat_k": {c: all(by[c]) for c in sorted(by)},
    }
