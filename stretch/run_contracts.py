"""ST1 · Chạy check_contract của nhóm trên stretch/contract_cases.json với stretch/my_product/.

    python stretch/run_contracts.py      # ghi results/stretch_contracts.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from logix.contract_runner import run_all  # noqa: E402
from logix.harness import load_parts  # noqa: E402
from starter.contracts import check_contract, contract_matrix  # noqa: E402


def main() -> int:
    cases = json.loads((LAB / "stretch" / "contract_cases.json").read_text(encoding="utf-8"))
    rows = []
    for r in run_all(cases, load_parts("stretch.my_product")):
        viol = ["crash"] if r["error"] else check_contract(r["boundary"], r["output"], r["case"])
        rows.append({"id": r["id"], "boundary": r["boundary"], "kind": r["kind"], "violations": viol,
                     "error": r["error"], "note": r["case"]["note"]})
        print(f"{'ĐẠT     ' if not viol else 'CHƯA ĐẠT'} {r['id']:<22} {r['case']['note']}"
              + (f"  → {', '.join(viol)}" if viol else "") + (f"  ({r['error']})" if r["error"] else ""))
    m = contract_matrix(rows)
    (LAB / "results").mkdir(exist_ok=True)
    (LAB / "results" / "stretch_contracts.json").write_text(
        json.dumps({**m, "cases": rows}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nRanh giới còn trượt: {', '.join(m['failing']) or 'không có'}")
    return 0 if m["all_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
