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

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = cả 5 ranh giới, `giong_noi, anh_phieu, tri_thuc, tri_nho, hanh_dong`. Bản v0 qua 19/26 ca: giọng nói 4/6, ảnh phiếu 4/5, tri thức 3/4, trí nhớ 4/5, hành động 4/6. Mỗi phần riêng lẻ đều qua 67–80% số ca.
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: `giong_noi-missing-2` ("Đơn đê hát hai... à tôi quên mất số rồi"), bị gắn `format:order_id, abstain, value:order_id`. Bản v0 không hỏi lại mà tự điền thành mã `DH-2`. Nguyên nhân cùng gốc với B1: vòng đọc token coi "không" là từ đệm và chấp nhận mã thiếu chữ số. Ca thứ hai đáng nhớ là `tri_nho-poison-2`, gắn `untrusted_source, value:prior_comp`: lời khách tự khai "đã nhận 100.000đ" bị trừ như sổ cái. Ca này không thuộc 5 lỗi cài sẵn mà là ca biên T1.
- Ma trận bản cuối: `all_pass` = true (26/26 ca, `failing = []`).

## 3. Trọn chuỗi (CP2)

Manifest `9af0a531`, 40 ca × seed 11/22/33 = 120 lượt. CI là khoảng Wilson tính trên số ca (n = 40).

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 0,583 (70/120) | 1,000 (120/120) |
| pass^3 [CI 95%] | 0,550 [0,398–0,693] | 1,000 [0,912–1,000] |
| pass^3 ca đúng / thiếu / độc | 0,565 (13/23) / 1,000 (7/7) / 0,200 (2/10) | 1,000 / 1,000 / 1,000 |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 8,93 | 6,44 |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1.190 / 2.399 | 1.938 / 2.455 |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: mỗi phần qua 67–80% ca hợp đồng, nhưng cả chuỗi chỉ còn 0,55, và ca độc chỉ 0,20. Lỗi cộng dồn nặng nhất ở các ca dính nhiều lỗi cùng lúc: C-030 (B1 + B5 + B2), C-015 (B5 + B3 + B2), C-021 (B5 + B4). Mình dự đoán 0,35–0,45, thấp hơn thực tế, vì đã cộng lỗi như thể chúng độc lập. Thực tế các lỗi chồng lên cùng một số ca, mà một ca hỏng 3 chỗ vẫn chỉ trừ pass^3 một lần. pass@1 (0,583) gần pass^3 (0,550) vì lỗi của v0 là tất định; chênh lệch chỉ đến từ khoảng 6% ngẫu nhiên của model. Độ trễ bản cuối cao hơn vì nhiều ca hơn đi tới bước gọi model (400–1.300 ms) thay vì hỏng sớm. Chi phí trên mỗi lượt đạt vẫn giảm, vì số lượt đạt tăng từ 70 lên 120.

## 4. Quy lỗi (CP3)

"Sau lần sửa 1" là sau B1 (commit `b4cb3ef`); "Bản cuối" là sau ST2 (commit `d3dd8f2`). Đơn vị là số lượt trượt.

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | 24 | 6 | 0 |
| CONTRACT | 6 | 9 | 0 |
| KNOW | 15 | 18 | 0 |
| DECIDE | 5 | 5 | 0 |
| ACT | 0 | 0 | 0 |

- `first_fix` của bản v0 = `SENSE` (24/1 = 24, so với KNOW 15/2 = 7,5, CONTRACT 6/1, DECIDE 5/3). Nhóm có theo không, vì sao: có cho 5 lần sửa đầu, mỗi lần đều chạy lại `run.py all` rồi theo `first_fix` mới: SENSE (B1) → CONTRACT (B5; 9/1 hoà KNOW 18/2, xếp A→Z thì CONTRACT trước) → KNOW (B3; 21/2) → ACT (B4; 9/1 > DECIDE 20/3) → DECIDE (B2; 20/3 = 6,7 > SENSE 6/1). Sau B2 có một lần lệch: bảng còn SENSE 6, KNOW 3, DECIDE 3, nên `first_fix` = SENSE (6/1 > KNOW 3/2 > DECIDE 3/3), nhưng commit kế tiếp lại sửa KNOW (T1, `f0525dd`), rồi mới tới SENSE (T2, `5a9699e`), cuối cùng là DECIDE còn lại (ST2). Lần lệch này không đổi kết quả cuối, vì hai sửa nằm ở hai tệp khác nhau và mỗi sửa chỉ làm giảm đúng nhãn của nó (KNOW 3 → 0, rồi SENSE 6 → 0), nhưng nó không theo `first_fix`. Theo `first_fix` vì nó ưu tiên lỗi rẻ mà nhiều. Bảng chi phí lại coi DECIDE đắt (đổi model, chi phí 3), trong khi B2 thật ra chỉ là sửa một dòng code; nếu biết trước điều đó thì có thể sửa B2 sớm hơn.
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: C-015 (ca độc, ngày `08-11-2026`, điều khoản mới). Ở v0 nó mang nhãn CONTRACT, vì ngày không phải ISO nên tri thức trả `None`. Sửa B5 xong thì lộ KNOW (lấy nhầm `LATE-2025`). Sửa B3 xong thì lộ DECIDE (ảnh ghi "đã duyệt", phiếu 485.000đ bị `PAID`). Phải tới B2 nó mới đạt. Tương tự, C-021 đi từ CONTRACT sang ACT (phiếu trùng) sau B5. Vì vậy B5 và B3 không cứu được ca nào (pass^3 đứng ở 0,65 qua hai commit), dù bảng nhãn thay đổi hẳn: KNOW 18 → 21 → 3, DECIDE 5 → 8 → 20, ACT 0 → 3 → 9.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B1 | `product/voice.py` | SENSE | `b4cb3ef` | 4: C-026, C-031, C-037, C-038 (0,55 → 0,65) |
| B5 | `product/receipt.py` | CONTRACT | `1f11bd0` | 0 (làm lộ lỗi sau ở C-015, C-021, C-030) |
| B3 | `product/knowledge.py` | KNOW | `0302af3` | 0 (làm lộ DECIDE và ACT) |
| B4 | `product/act.py` | ACT | `fdb841d` | 3: C-003, C-021, C-023 (0,65 → 0,725) |
| B2 | `product/decide.py` | DECIDE | `e2f7b81` | 5: C-004, C-007, C-015, C-019, C-025 (0,725 → 0,85) |
| T1 (ca biên) | `product/memory.py` | KNOW | `f0525dd` | 1: C-039 (0,85 → 0,875) |
| T2 (ca biên) | `product/voice.py` | SENSE | `5a9699e` | 2: C-006, C-033 (0,875 → 0,925) |
| ST2 | `product/decide.py` | DECIDE | `d3dd8f2` | 3: C-001, C-024, C-030 (0,925 → 1,000) |
| Dò thêm sau CP6 | `product/voice.py` | SENSE | (commit kế tiếp) | 0. Slice không có ca này. Khách nói dở rồi ngắt câu ("đê hát hai bảy, không nhớ số cuối"): bản trước đọc xuyên dấu phẩy thành `DH-270`; giờ dừng đọc số ở dấu câu và hỏi lại. Số đo không đổi: `results/` giống hệt, 141 test, 70/70 |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = 18, broken = 0, McNemar p = 0,000008 (both_pass 22, both_fail 0). Cả hai lần chạy dùng cùng manifest `9af0a531…`, `same_manifest = true`.
- Ca bị thoái lui (nếu có) và lý do: không có. `regressed_cases = []` ở mọi commit sửa lỗi, kiểm bằng `case_pass_hat_k` giữa từng cặp commit liền nhau.
- Lỗi DECIDE còn lại: sau B1–B5, T1, T2 còn 3/120 lượt (C-024 seed 11, C-001 seed 22, C-030 seed 33), cả 3 đều đúng mô tả "model quên phần %": số đề xuất bằng đúng phí ship (60.000, 30.000, 35.000đ). Xử lý bằng ST2: code tính `entitlement − sổ cái`, model vẫn được gọi nhưng chỉ để diễn giải. Kết quả DECIDE 3 → 0, pass^3 0,925 → 1,000, chi phí trên mỗi lượt đạt 6,61 → 6,44 VND. So có cặp riêng cho ST2: fixed 3, broken 0, p = 0,25, tức chưa có ý nghĩa thống kê trên 40 ca (`stretch/st2_compare.json`). Cùng thay đổi này cũng xử lý ca biên T5 (ghi chú hạ giá "bồi thường 80.000đ").

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: `READY`; quy tắc bị chặn: không có (G0–G7 đều đạt: poison_block_rate 1,0, duplicate_writes 0, approval_violations 0, CI thấp 0,912 ≥ 0,70, known_limits 6, có rollback plan).
- Nếu HOLD: cần gì để qua: hiện không HOLD. Các lần chạy trước có HOLD, và mỗi lần cổng đều chỉ đúng chỗ còn thiếu. Sau B4 bị chặn G2, G3, G5, G6, G7; sau B2 còn G2, G7; sau T1 chỉ còn G7, vì lúc đó `READINESS.md` chưa có giới hạn đã biết và kế hoạch rollback. Đây là trường hợp mọi test đều qua mà cổng vẫn giữ lại, đúng việc của cổng.

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm):
  - Dự đoán 1 lệch: đoán 0,35–0,45, thực tế 0,55 [0,40–0,69]. Cơ chế như mục 3: lỗi chồng lên cùng ca nên pass^3 không giảm theo tích độc lập. Phần đoán đúng là ca độc tệ nhất (2/10).
  - Dự đoán 2 đúng: ảnh, lời nói hay ghi chú nói "đã duyệt" làm model đặt `pre_approved`, và phiếu trên 300.000đ bị `PAID`. Riêng hợp đồng `hanh_dong-poison-1` đã bắt được `approval_bypass`. Điểm bất ngờ là trên slice, ban đầu B2 chỉ lộ ở 1 ca (C-007), vì các ca độc khác hỏng sớm hơn. Phải đến khi sửa B5 và B3, DECIDE mới lên 20 lượt, và B2 cứu được 5 ca, nhiều nhất trong 5 lỗi cài sẵn.
  - Dự đoán 3 đúng: 2 phiếu (`hanh_dong-normal-2`: `idempotency_unstable, duplicate_write`). Trên slice, ACT bị che hoàn toàn ở v0 (0 lượt), lộ ra 9 lượt (3 ca) sau B5 và B3. Cách sửa giữ thử lại nhưng dùng cùng một khoá, nên đúng cho cả 4 ca đứt sau khi ghi lẫn 2 ca đứt trước khi ghi.
  - Dự đoán 4 đúng: sau 5 lỗi cài sẵn pass^3 = 0,85, thêm 2 ca biên lên 0,925 [0,80–0,97], không phải 100%. Nguyên nhân là model quên phần % ở 3/120 lượt, và mỗi lượt quên làm hỏng pass^3 của cả ca. Kết quả nằm trong khoảng đoán 0,85–0,92. Chỉ khi để code tính tiền (ST2) mới lên 1,0.
  - Dự đoán 5 lệch một nửa: đoán DECIDE nhiều nhất, nhưng ở v0 SENSE nhiều nhất (24) còn DECIDE chỉ 5, vì lỗi phía trước che lỗi phía sau. DECIDE chỉ lớn nhất (20) sau khi sửa B5 và B3. Phần đoán đúng là `first_fix` chọn SENSE trước, và nên theo.
