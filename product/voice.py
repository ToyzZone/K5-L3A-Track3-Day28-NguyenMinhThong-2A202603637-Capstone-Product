"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}   # "không" là chữ số 0, không phải từ đệm
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)
_SPOKEN = re.compile(r"đê\s+hát", re.I)
# Dấu câu là token riêng -> ngắt đọc số: "hai bảy, không nhớ" không được thành DH-270.
_TOKEN = re.compile(r"[,.!?…]|[^\s,.!?…]+")


def _read_spoken(transcript: str, m: re.Match) -> tuple[str, str] | None:
    """Đọc đúng 3 chữ số sau "đê hát". Đọc dở (< 3 số) -> None để hỏi lại, không tự điền."""
    digits: list[str] = []
    for tok in _TOKEN.finditer(transcript, m.end()):
        w = tok.group(0).lower()
        if w in WORD2DIGIT:
            digits.append(WORD2DIGIT[w])
            if len(digits) == 3:
                return "DH-" + "".join(digits), transcript[m.start():tok.end()]
        elif w not in FILLERS:
            break
    return None


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md)."""
    # (vị trí, mã hoặc None nếu đọc dở, bằng chứng, độ tin)
    mentions = [(m.start(), f"DH-{m.group(2)}", m.group(0), 0.95) for m in _WRITTEN.finditer(transcript)]
    for m in _SPOKEN.finditer(transcript):
        got = _read_spoken(transcript, m)
        mentions.append((m.start(), *(got or (None, "")), 0.8))
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    if mentions:
        # Khách tự sửa ("à nhầm, đơn X mới đúng") -> mã nói SAU CÙNG là mã thật; nói dở ở lần cuối -> hỏi lại.
        # ponytail: "sau cùng" = lần nhắc cuối trong transcript; nếu khách nhắc thêm đơn khác để so sánh thì cần NLU thật.
        _, oid, evidence, conf = max(mentions, key=lambda m: m[0])
        if oid:
            out.update(order_id=oid, confidence=conf, evidence=evidence, ask_back=False)
    return out
