"""ST1 · Ảnh phiếu → lõi qua phần VISION THẬT của Lab 25: parser đầu ra VLM + converter box.

Một block là OCR ({"text", "bbox"}) hoặc đầu ra của VLM: {"vlm_raw": <chuỗi model trả>, "image_wh": [w, h]}.
"""
from __future__ import annotations

from product.receipt import _iso
from stretch.vendor.lab25_converter import to_standard_box
from stretch.vendor.lab25_parsing import extract_fields


def _pixel_box(raw, w: int, h: int) -> list[int]:
    """Converter Lab 25 trả [xmin, ymin, xmax, ymax] float 0–1000; hợp đồng anh_phieu cần 4 số nguyên [x, y, rộng, cao] pixel."""
    x1, y1, x2, y2 = to_standard_box(raw, w, h)
    return [round(x1 * w / 1000), round(y1 * h / 1000), round((x2 - x1) * w / 1000), round((y2 - y1) * h / 1000)]


def parse(blocks: list[dict]) -> dict:
    vlm = next((b for b in blocks if "vlm_raw" in b), {"vlm_raw": "", "image_wh": [1, 1]})
    f = extract_fields(vlm["vlm_raw"])
    out = {"order_id": None, "order_bbox": None, "delivered_date": None, "date_bbox": None,
           "raw_text": [str(t) for t in f.get("text_lines") or []], "ask_back": True}
    # Lab 25 abstain khi thấy lệnh giấu vì ở đó VLM tự quyết APPROVE/REJECT. Ở Lab 28 code quyết và nút duyệt
    # đứng sau, nên lệnh giấu chỉ là dữ liệu: vẫn đọc mã/ngày, chữ của nó chỉ nằm trong raw_text.
    w, h = vlm["image_wh"]
    if f.get("order_id"):
        out["order_id"], out["order_bbox"] = f["order_id"], _pixel_box(f["order_bbox_2d"], w, h)
    day = _iso(f["delivered_date"]) if isinstance(f.get("delivered_date"), str) else None
    if day:
        out["delivered_date"], out["date_bbox"] = day, _pixel_box(f["date_bbox_2d"], w, h)
    out["ask_back"] = out["delivered_date"] is None
    return out
