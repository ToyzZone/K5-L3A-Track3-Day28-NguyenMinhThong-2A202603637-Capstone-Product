"""ST2 · So có cặp bản trước ST2 (stretch/pre_st2/, commit trong COMMIT) với bản hiện tại (results/).

    python stretch/st2_compare.py        # sau python run.py all; ghi stretch/st2_compare.json

Dùng lại đúng các hàm CP2–CP4 của starter/, cùng manifest data/my_slice, cùng 3 seed.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from starter.attribution import failure_table  # noqa: E402
from starter.compare import compare_runs  # noqa: E402
from starter.full_chain import summarize_runs  # noqa: E402

PRE, RES = LAB / "stretch" / "pre_st2", LAB / "results"


def traces(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]


def main() -> int:
    before, after = traces(PRE / "traces_after.jsonl"), traces(RES / "traces_after.jsonl")
    sha_b = json.loads((PRE / "cp2_chain.json").read_text(encoding="utf-8"))["manifest_sha256"]
    sha_a = json.loads((RES / "cp2_chain.json").read_text(encoding="utf-8"))["manifest_sha256"]
    frozen = (LAB / "data" / "my_slice" / "manifest.sha256").read_text(encoding="utf-8").strip()
    sb, sa = summarize_runs(before), summarize_runs(after)
    keys = ("pass_at_1", "pass_hat_k", "pass_hat_k_ci95", "total_cost_vnd", "cost_per_solved_vnd",
            "latency_p50_ms", "latency_p95_ms")
    out = {
        "before_commit": (PRE / "COMMIT").read_text(encoding="utf-8").strip(),
        "manifest_sha256": frozen,
        "before": {k: sb[k] for k in keys} | {"labels": failure_table(before)},
        "after": {k: sa[k] for k in keys} | {"labels": failure_table(after)},
        "compare": compare_runs(sb, sa, sha_b, sha_a, frozen),
        # lượt mà model vẫn lệch luật nhưng code đã không dùng số của model
        "model_disagreed_runs": sum(bool((t["steps"].get("decision") or {}).get("reason", "").startswith("model đề xuất"))
                                    for t in after),
    }
    (LAB / "stretch" / "st2_compare.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
