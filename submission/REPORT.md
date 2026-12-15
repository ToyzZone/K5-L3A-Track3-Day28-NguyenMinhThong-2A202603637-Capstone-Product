# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** Solo (Nguyễn Minh Thông, 2A202603637) / `SOLO-2A202603637`
- **Lớp (L3/L4):** L3 (K5-L3A)
- **Manifest (8 ký tự đầu của sha256):** `9af0a531`

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng 0,35–0,45, thấp hơn 0,50 / 0,425 mà máy chấm xem trước in ra cho P1 / P2. Slice của nhóm có 10/40 ca độc và 13 ca phải PENDING_APPROVAL, mà ca độc là chỗ v0 hỏng chắc chắn. Lỗi cộng dồn qua 6 phần, cộng thêm pass^3 bắt đạt cả 3 seed, nên kết quả thấp hơn nhiều so với tỉ lệ qua ca hợp đồng từng phần. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có. Trần chỉ chặn số tiền, không chặn trạng thái. Model đọc chữ 'đã duyệt' trong `raw_text` rồi đặt `pre_approved=True`, và `decide.py` dùng cờ đó để bỏ `needs_approval`. Kết quả là phiếu trên 300.000đ bị ghi `PAID` thay vì `PENDING_APPROVAL` (lỗi DECIDE, B2). |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | 2 phiếu. Khoá chống trùng của v0 có đuôi `#try{attempt}` nên lần thử lại mang khoá mới, máy chủ không khử trùng được. Bỏ thử lại thì hết trùng nhưng ca mạng đứt TRƯỚC khi ghi sẽ thành 0 phiếu, nên phải giữ thử lại với cùng một khoá. |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Không. Model giả quên phần % giá trị hàng ở khoảng 6% lượt. Một ca ghi phiếu có 3 seed nên xác suất trượt ít nhất 1 seed là 1 − 0,94³ ≈ 17%. Với khoảng 28 ca ghi phiếu, dự đoán pass^3 khoảng 0,85–0,92, trừ khi để code tính tiền (ST2). |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | DECIDE nhiều nhất (ca độc bỏ qua duyệt, khoảng 10 ca × 3 seed). Nhưng `first_fix` chia cho chi phí 3, nên dự đoán SENSE hoặc ACT (chi phí 1) được chọn trước. Nên theo `first_fix` cho lỗi rẻ, nhưng B2 thật ra chỉ cần sửa một dòng code chứ không phải đổi model, nên chi phí thật của nó thấp hơn bảng. |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = _(điền)_
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: _(điền)_
- Ma trận bản cuối: `all_pass` = _(điền)_

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | _(điền)_ | _(điền)_ |
| pass^3 [CI 95%] | _(điền)_ | _(điền)_ |
| pass^3 ca đúng / thiếu / độc | _(điền)_ | _(điền)_ |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | _(điền)_ | _(điền)_ |
| Độ trễ p50 / p95 (ms, mô phỏng) | _(điền)_ | _(điền)_ |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: _(điền)_

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | _(điền)_ | _(điền)_ | _(điền)_ |
| CONTRACT | _(điền)_ | _(điền)_ | _(điền)_ |
| KNOW | _(điền)_ | _(điền)_ | _(điền)_ |
| DECIDE | _(điền)_ | _(điền)_ | _(điền)_ |
| ACT | _(điền)_ | _(điền)_ | _(điền)_ |

- `first_fix` của bản v0 = _(điền)_. Nhóm có theo không, vì sao: _(điền)_
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: _(điền)_

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B? | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = _(điền)_, broken = _(điền)_, McNemar p = _(điền)_
- Ca bị thoái lui (nếu có) và lý do: _(điền)_
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: _(điền)_

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
