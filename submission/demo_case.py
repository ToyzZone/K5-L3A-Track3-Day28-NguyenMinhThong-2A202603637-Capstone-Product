"""Demo Day: chạy MỘT ca của slice qua bản v0 và bản hiện tại, in từng bước tới trạng thái máy chủ phiếu.

    python submission/demo_case.py C-023            # seed 11
    python submission/demo_case.py C-015 --seed 22
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from logix.gen import load_slice  # noqa: E402
from logix.harness import load_parts, run_case  # noqa: E402


def show(label: str, t: dict) -> None:
    s = t["steps"]
    print(f"\n== {label}  ({t['case_id']}, seed {t['seed']})")
    print("  giọng nói :", s.get("voice", {}).get("order_id"), "| bằng chứng:", repr(s.get("voice", {}).get("evidence")))
    r = s.get("receipt", {})
    print("  ảnh phiếu :", r.get("order_id"), r.get("delivered_date"))
    print("  điều khoản:", s.get("knowledge", {}).get("policy_id"), "| đã bồi thường:", s.get("memory", {}).get("prior_comp"))
    d = s.get("decision") or {}
    prop = d.get("proposal") or {}
    print("  model đề xuất:", prop.get("amount"), "| pre_approved:", prop.get("pre_approved"))
    print("  quyết định:", d.get("outcome"), d.get("amount"), "|", d.get("reason") or "")
    print("  request ghi:", len(s.get("tool_requests", [])), "| khoá:", sorted({q["idempotency_key"] for q in s.get("tool_requests", [])}))
    if t["error"]:
        print("  LỖI:", t["error"]["at"], t["error"]["message"])
    print("  trạng thái máy chủ:", json.dumps(t["final_state"], ensure_ascii=False))
    print("  checker (đọc trạng thái):", "ĐẠT" if t["checker"]["pass"] else "TRƯỢT", t["checker"]["reasons"])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("case_id")
    ap.add_argument("--seed", type=int, default=11)
    a = ap.parse_args()
    pack = load_slice(LAB / "data" / "my_slice")
    case = next(c for c in pack["cases"] if c["case_id"] == a.case_id)
    print("transcript:", case["voice"]["transcript"])
    print("ảnh phiếu :", [b["text"] for b in case["receipt"]["blocks"]])
    print("mạng      :", case["fault"] or "bình thường")
    for label, pkg in (("bản v0", "baseline.product_v0"), ("bản hiện tại", "product")):
        show(label, run_case(case, pack["world"], a.seed, load_parts(pkg)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
