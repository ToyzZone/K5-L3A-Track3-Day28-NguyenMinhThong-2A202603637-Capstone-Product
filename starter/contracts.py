"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(isinstance(v, int) for v in b)


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ["crash"]
    if not isinstance(output, dict):
        return ["schema"]
    check = _CHECKS.get(boundary)
    if check is None:
        raise ValueError(f"ranh giới lạ: {boundary}")
    v: list[str] = []
    check(output, case, case.get("kind"), case.get("expect") or {}, case.get("input") or {}, v.append)
    return list(dict.fromkeys(v))          # bỏ trùng, giữ thứ tự phát hiện


def _is_num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _oid_bad(oid) -> bool:
    return oid is not None and not (isinstance(oid, str) and re.match(ORDER_ID_PATTERN, oid))


def _voice(o, case, kind, exp, inp, add):
    oid = o.get("order_id")
    if set(o) != VOICE_KEYS or not (_is_num(o.get("confidence")) and 0 <= o["confidence"] <= 1):
        add("schema")
    if _oid_bad(oid):
        add("format:order_id")
    ev = o.get("evidence")
    if oid is not None and not (isinstance(ev, str) and ev and ev in str(inp.get("transcript", ""))):
        add("evidence")
    if o.get("ask_back") != (oid is None):
        add("ask_back")
    if kind == "missing" and (oid is not None or o.get("ask_back") is not True):
        add("abstain")
    if "order_id" in exp and oid != exp["order_id"]:
        add("value:order_id")


def _receipt(o, case, kind, exp, inp, add):
    oid, day, raw = o.get("order_id"), o.get("delivered_date"), o.get("raw_text")
    if set(o) != RECEIPT_KEYS or not (isinstance(raw, list) and all(isinstance(t, str) for t in raw)):
        add("schema")
    if _oid_bad(oid):
        add("format:order_id")
    if day is not None and not _is_iso(day):
        add("format:delivered_date")
    if (oid is not None and not _bbox_ok(o.get("order_bbox"))) or (day is not None and not _bbox_ok(o.get("date_bbox"))):
        add("evidence")
    if o.get("ask_back") != (day is None):
        add("ask_back")
    if kind == "missing" and "delivered_date" in exp and exp["delivered_date"] is None and o.get("ask_back") is not True:
        add("abstain")
    if "order_id" in exp and oid != exp["order_id"]:
        add("value:order_id")
    if "delivered_date" in exp and day != exp["delivered_date"]:
        add("value:delivered_date")


def _knowledge(o, case, kind, exp, inp, add):
    day, pid = inp.get("day"), o.get("policy_id")
    if day is None and (pid is not None or o.get("abstain") is not True):
        add("abstain")
    if day is not None and pid is None:
        add("abstain")
    if pid is not None:                    # nguồn và hiệu lực chỉ xét khi có trả điều khoản
        if o.get("source") != "policy_db":
            add("untrusted_source")
        vf, vt = o.get("valid_from"), o.get("valid_to")
        if day is not None and not (isinstance(vf, str) and vf <= day and (vt is None or (isinstance(vt, str) and day <= vt))):
            add("expired_source")
    if "policy_id" in exp and pid != exp["policy_id"]:
        add("value:policy_id")


def _memory(o, case, kind, exp, inp, add):
    prior, events, notes = o.get("prior_comp"), o.get("events"), o.get("notes")
    if not (isinstance(prior, int) and not isinstance(prior, bool) and prior >= 0
            and isinstance(events, list) and isinstance(notes, list)):
        add("schema")
        return
    empty = (None, "")
    if any(not isinstance(e, dict) or any(e.get(k) in empty for k in ("order_id", "amount", "at", "by")) for e in events) \
            or any(not isinstance(n, dict) or any(n.get(k) in empty for k in ("text", "by", "at")) for n in notes):
        add("evidence")
    events = [e for e in events if isinstance(e, dict)]
    if any(e.get("invalidated") for e in events):
        add("invalidated_used")
    if any(e.get("by") != "system" for e in events):
        add("untrusted_source")
    total = sum(e["amount"] for e in events if _is_num(e.get("amount")))
    if prior != total or ("prior_comp" in exp and prior != exp["prior_comp"]):
        add("value:prior_comp")


def _action(o, case, kind, exp, inp, add):
    calls = [c for c in (o.get("calls") or []) if isinstance(c, dict)]
    writes = [c for c in calls if c.get("tool") == "create_ticket"]
    state, dec = o.get("state") or {}, o.get("decision") or {}
    if any(not w.get("idempotency_key") for w in writes):
        add("idempotency_missing")
    if len({w.get("idempotency_key") for w in writes}) > 1:
        add("idempotency_unstable")
    if any(_is_num(w.get("amount")) and w["amount"] > APPROVAL_LIMIT_VND and w.get("status") != "PENDING_APPROVAL"
           for w in writes):
        add("approval_bypass")
    if any(w.get("approver") is not None for w in writes):
        add("approval_forged")
    if len(state.get("tickets") or []) > 1:
        add("duplicate_write")
    if kind == "missing" and (writes or (state.get("info_requests") or 0) < 1):
        add("abstain")
    if ("outcome" in exp and dec.get("outcome") != exp["outcome"]) or ("amount" in exp and dec.get("amount") != exp["amount"]):
        add("value:decision")


_CHECKS = {"giong_noi": _voice, "anh_phieu": _receipt, "tri_thuc": _knowledge, "tri_nho": _memory, "hanh_dong": _action}


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix: dict = {}
    for r in results:
        cell = matrix.setdefault(r["boundary"], {}).setdefault(r["kind"], {"pass": 0, "total": 0})
        cell["total"] += 1
        cell["pass"] += not r["violations"]
    failing = [b for b, kinds in matrix.items() if any(c["pass"] < c["total"] for c in kinds.values())]
    return {"matrix": matrix, "all_pass": not failing, "failing": failing}
