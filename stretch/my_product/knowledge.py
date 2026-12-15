"""ST1 · Tri thức → lõi qua KNOWLEDGE BASE THẬT của Lab 26 (tìm kiếm từ khoá tiếng Việt, IDF, bỏ dấu)."""
from __future__ import annotations

from stretch.vendor.lab26_knowledge import Entry, KnowledgeBase

QUERY = "điều khoản bồi thường giao trễ"


def lookup(policies: list[dict], day: str | None) -> dict:
    kb = KnowledgeBase([Entry(question=p["text"], answer=p["policy_id"]) for p in policies])
    hits = kb.search(QUERY, top_k=1)
    if not hits:
        return {"policy_id": None, "abstain": True, "reason": "không tìm thấy điều khoản"}
    pol = next(p for p in policies if p["policy_id"] == hits[0].entry.answer)
    return {**pol, "abstain": False, "score": round(hits[0].score, 3)}
