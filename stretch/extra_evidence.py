"""Tái tạo các con số nằm ngoài results/: stress 15 lát sinh mới + chạy lát với phần thật Lab 24/26.

Chạy: python3 stretch/extra_evidence.py  ->  stretch/extra_evidence.json
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from logix.gen import VARIANTS, gen_slice, load_slice, write_slice  # noqa: E402
from logix.harness import load_parts, run_slice  # noqa: E402
from starter.full_chain import summarize_runs  # noqa: E402
from starter.readiness import approval_violations, duplicate_writes  # noqa: E402


def stress(tmp: Path) -> dict:
    """5 biến thể x 3 seed, 60 ca/lát, bẫy 0.5 -> evaluate.py chấm R4 (bug ẩn) và R7 (pass^3) trên từng lát."""
    packs = []
    for vi, v in enumerate(VARIANTS):
        for seed in (101, 202, 303):
            d = tmp / f"v{vi}_s{seed}"
            write_slice(d, gen_slice(seed * 7 + vi, n=60, variant=dict(v, traps=0.5), prefix=f"S{vi}{seed}"))
            packs.append(str(d))
    out = tmp / "score.json"
    subprocess.run([sys.executable, "evaluate.py", "--packs", *packs, "--out", str(out)],
                   cwd=ROOT, check=True, capture_output=True)
    s = json.loads(out.read_text(encoding="utf-8"))
    return {"packs": len(packs), "R4": s["rows"]["R4"], "R7": s["rows"]["R7"], "notes": {k: s["notes"][k] for k in ("R4", "R7")}}


def mixed() -> dict:
    """Lát của tôi với knowledge = Lab 26 KnowledgeBase, act = Lab 24 ResilientGateway (phần còn lại là product/)."""
    real = load_parts("stretch.my_product")
    parts = {**load_parts("product"), "knowledge": real["knowledge"], "act": real["act"]}
    tr = run_slice(load_slice(str(ROOT / "data/my_slice")), parts)
    s = summarize_runs(tr)
    return {"pass_hat_k": s["pass_hat_k"], "pass_hat_k_ci95": s["pass_hat_k_ci95"],
            "duplicate_writes": duplicate_writes(tr), "approval_violations": approval_violations(tr),
            "errors": sum(bool(t["error"]) for t in tr)}


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        res = {"stress": stress(Path(tmp)), "mixed_lab24_lab26": mixed()}
    (ROOT / "stretch/extra_evidence.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=2))
