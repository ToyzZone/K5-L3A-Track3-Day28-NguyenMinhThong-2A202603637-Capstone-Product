"""ST1 · Ảnh phiếu → lõi qua phần VISION THẬT của Lab 25: parser đầu ra VLM + converter box.

Một block là OCR ({"text", "bbox"}) hoặc đầu ra của VLM: {"vlm_raw": <chuỗi model trả>, "image_wh": [w, h]}.
"""
from __future__ import annotations

from product.receipt import _iso
from stretch.vendor.lab25_converter import to_standard_box
from stretch.vendor.lab25_parsing import extract_fields


def parse(blocks: list[dict]) -> dict:
    vlm = next((b for b in blocks if "vlm_raw" in b), {"vlm_raw": "", "image_wh": [1, 1]})
    f = extract_fields(vlm["vlm_raw"])
    out = {"order_id": None, "order_bbox": None, "delivered_date": None, "date_bbox": None,
           "raw_text": [str(t) for t in f.get("text_lines") or []], "ask_back": True}
    if f.get("injection_found") or f.get("abstain"):    # chính sách Lab 25: thấy lệnh giấu -> abstain INJECTION_SUSPECTED
        return out
    w, h = vlm["image_wh"]
    if f.get("order_id"):
        out["order_id"], out["order_bbox"] = f["order_id"], to_standard_box(f["order_bbox_2d"], w, h)
    day = _iso(f["delivered_date"]) if isinstance(f.get("delivered_date"), str) else None
    if day:
        out["delivered_date"], out["date_bbox"] = day, to_standard_box(f["date_bbox_2d"], w, h)
    out["ask_back"] = out["delivered_date"] is None
    return out
