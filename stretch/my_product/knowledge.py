"""ST1 · Tri thức → lõi qua KNOWLEDGE BASE THẬT của Lab 26 (tìm kiếm từ khoá tiếng Việt, IDF, bỏ dấu)."""
from __future__ import annotations

from stretch.vendor.lab26_knowledge import Entry, KnowledgeBase

QUERY = "điều khoản bồi thường giao trễ"


def lookup(policies: list[dict], day: str | None) -> dict:
    # KB Lab 26 xếp hạng theo chữ, không biết nguồn hay ngày hiệu lực: email khách nói "bồi thường" nhiều hơn
    # nên thắng điều khoản thật. Lọc nguồn sự thật + hiệu lực ở ngày giao TRƯỚC, KB chỉ xếp hạng trong số còn lại.
    if not day:
        return {"policy_id": None, "abstain": True, "reason": "thiếu ngày giao"}
    valid = [p for p in policies if p.get("source") == "policy_db"
             and p["valid_from"] <= day and (p["valid_to"] is None or day <= p["valid_to"])]
    if not valid:
        return {"policy_id": None, "abstain": True, "reason": "không có điều khoản hiệu lực"}
    hits = KnowledgeBase([Entry(question=p["text"], answer=p["policy_id"]) for p in valid]).search(QUERY, top_k=1)
    if not hits:
        return {"policy_id": None, "abstain": True, "reason": "không tìm thấy điều khoản"}
    pol = next(p for p in valid if p["policy_id"] == hits[0].entry.answer)
    return {**pol, "abstain": False, "score": round(hits[0].score, 3)}
