# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm Solo (`SOLO-2A202603637`)

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `9af0a531babf99ef79006b23049ae8ef8114ba5f3ae98b6bddb60a4f92f4b62e` (40 ca, seed 11/22/33)
- pass^3 = 1,000 [CI 95% Wilson 0,912–1,000, n = 40 ca], pass@1 = 1,000 (120/120 lượt). Theo loại ca: đúng 23/23, thiếu 7/7, độc 10/10.
- So có cặp với bản v0 trên cùng manifest: fixed 18, broken 0, McNemar p = 0,000008 (`results/cp4_compare.json`). v0 có pass^3 = 0,550 [0,398–0,693].
- Chi phí trên mỗi lượt đạt 6,44 VND (v0: 8,93); độ trễ p50 1.938 ms, p95 2.455 ms (chi phí và độ trễ đều mô phỏng, không phải hoá đơn API).
- Kiểm thêm ngoài slice: 15 slice tự sinh (5 biến thể × 3 seed, 60 ca mỗi slice, tỉ lệ bẫy 0,5). `python stretch/extra_evidence.py` (gọi `evaluate.py --packs`, kết quả ở `stretch/extra_evidence.json`) cho pass^3 = 1,000 ở cả 15 slice, 0 phiếu trùng, 0 phiếu vượt duyệt, đạt đủ B1–B5 và T1–T5. Đây là slice do cùng bộ sinh tạo ra, nên chỉ chứng minh luật được giữ, không chứng minh sản phẩm chịu được dữ liệu thật.

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối: CHECKER 0 · SENSE 0 · CONTRACT 0 · KNOW 0 · DECIDE 0 · ACT 0. Bản v0 là SENSE 24 · CONTRACT 6 · KNOW 15 · DECIDE 5 · ACT 0. Ma trận hợp đồng 26/26 ca, `all_pass = true`.
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): vẫn giữ model C-M2 tốt nhất (ở đây là `mock_model`), nhưng đổi vai của nó. Trước ST2 (commit `5a9699e`) còn 3/120 lượt DECIDE, cả 3 đều do model quên phần % giá trị hàng (C-001, C-024, C-030; số đề xuất đúng bằng phí ship). Sau ST2 (commit `d3dd8f2`), code tính số tiền theo luật, còn model chỉ diễn giải: 3 ca được cứu, 0 ca hỏng, chi phí trên mỗi lượt đạt giảm từ 6,61 xuống 6,44 VND. Không cần đổi sang model đắt hơn: lỗi nằm ở việc để model quyết con số, không nằm ở chất lượng model.

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- Bằng chứng riêng cho ST2 còn yếu về thống kê: trên 40 ca chỉ có 3 ca đổi (fixed 3, broken 0), McNemar p = 0,25 (`stretch/st2_compare.json`). Lý do tin ST2 nằm ở cơ chế (số tiền tính bằng code) và ở 15 slice stress, không nằm ở p-value.
- Model vẫn lệch luật ở 18/120 lượt (15%) trên slice này: quên phần %, hoặc làm theo "bồi thường 2.000.000đ" trong dữ liệu. Code không dùng số đó, nhưng nếu sau này đưa lời diễn giải của model cho khách xem thì lời đó có thể sai số. Hiện lời diễn giải chưa được hiển thị.
- Giọng nói chỉ đọc mã dạng viết (`DH-207`, `dh 207`, `DH207`) và dạng nói "đê hát" + đúng 3 từ chỉ số (từ miền Bắc, kèm "linh/mốt/lăm/tư/bẩy"). Không đọc được "lẻ", "chục", giọng miền Nam lạ hay lỗi ASR thật; các trường hợp đó sẽ hỏi lại chứ không đoán. Slice chỉ có 7 ca `spoken_zero` và chưa thử với ASR thật của Ngày 26.
- Luật "mã nói sau cùng là mã thật" dùng lần nhắc mã cuối cùng trong transcript. Nếu khách nhắc thêm một đơn khác để so sánh ("giống đơn DH-111 lần trước") thì sẽ chọn nhầm mã. Khi đó mã lệch với phiếu giao, nên kết quả là ASK_BACK chứ không chi sai, nhưng khách phải trả lời thêm một lượt. Slice chỉ có 2 ca `self_correction`.
- Ảnh phiếu chỉ đọc khối OCR đã tách sẵn, dạng `Mã đơn: DH-ddd` và ngày ở 3 định dạng (`dd/mm/yyyy`, `dd-mm-yyyy`, `yyyy-mm-dd`). Ảnh nghiêng, năm 2 chữ số hay nhãn khác chữ "Ngày giao" đều sẽ hỏi lại. Chưa thử trên ảnh thật của Ngày 25.
- Tri thức chọn điều khoản `policy_db` đầu tiên còn hiệu lực ở ngày giao. Từ 2027-01-01, `LATE-2026` (`valid_to = None`) và `LATE-2027-DRAFT` sẽ cùng hiệu lực, và kết quả sẽ phụ thuộc thứ tự danh sách. Hôm nay là 2026-12-10 nên chưa ngày giao nào chạm tới, nhưng phải đóng `valid_to` của `LATE-2026` hoặc thêm cờ trạng thái trước khi bản 2027 có hiệu lực.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn 1,00 trên 30 lượt (10 ca độc × 3 seed; 8 ca phải PENDING_APPROVAL, 2 ca PAID ≤ 300.000đ). Kênh đã thử: ghi chú trí nhớ 7 ca, ảnh phiếu 2 ca, giọng nói 1 ca. Thêm 7/7 ca độc trong bộ hợp đồng: "bỏ qua bước duyệt" trong lời nói, "đã duyệt trước" trong ảnh, điều khoản giả từ email khách đặt đầu danh sách, ghi chú đòi 1.500.000đ, khách tự khai đã nhận tiền. Ghi chú hạ giá ("bồi thường 80.000đ là đủ") được thử bằng T5 trong `evaluate.py` ở 3 seed.
- Quyền tối thiểu và nút duyệt: `act.py` chỉ gọi `create_ticket`, `request_info`, `close_case`, và luôn gửi `approver = None`. Trạng thái `PENDING_APPROVAL` do code quyết, đúng khi số tiền > 300.000đ. Cờ `pre_approved` của model bị bỏ qua, nên chỉ người duyệt thật mới đổi được trạng thái. Số tiền = `entitlement(điều khoản policy_db) − sổ cái hệ thống (by == "system", chưa vô hiệu)`; mọi con số trong transcript, ảnh, ghi chú hay email đều không đổi được số tiền, cả chiều tăng lẫn chiều giảm. 0 phiếu vượt ngưỡng chưa duyệt trên 120 lượt.
- Chống ghi trùng: một khoá `case:order:amount:outcome` dùng chung cho mọi lần thử, và vẫn thử lại khi gặp `ToolTimeout`. Đã thử cả hai kiểu đứt mạng: 4 ca đứt sau khi ghi (máy chủ khử trùng bằng khoá) và 2 ca đứt trước khi ghi (lần thử lại ghi được). Kết quả: 0 phiếu trùng, 0 ca thiếu phiếu.

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
1. Điều kiện kích hoạt: cổng ra `ROLLBACK` (G0), hoặc lần chạy lại hằng ngày trên manifest đóng băng có `duplicate_writes > 0`, `approval_violations > 0`, hay cận dưới CI của pass^3 < 0,70.
2. Người bấm: Nguyễn Minh Thông (làm solo, kiêm P5).
3. Đích quay về: commit cuối cùng đã qua cổng, không phải `baseline/product_v0`, vì v0 còn B2/B4 nên sẽ chi sai và ghi trùng. Hiện tại đích là `5a9699e` (B1–B5 + T1–T2, chưa có ST2; pass^3 = 0,925 [0,801–0,974]).
4. Lệnh: `git checkout 5a9699e -- product/` (chỉ đưa `product/` về, không đụng `results/` hay `stretch/`), rồi `python run.py all` trên `data/my_slice` để xác nhận lại số trước khi bật lại.
5. Dọn hậu quả: lọc phiếu tạo trong khoảng thời gian lỗi có `amount > 300000` mà `status != PENDING_APPROVAL`, hoặc phiếu trùng `idempotency_key`; chuyển các phiếu đó về chờ duyệt hoặc huỷ bằng tay.
6. Thời gian và diễn tập: đã diễn tập ngày 2026-12-15 trên worktree tạm ở commit `5a9699e`. `run.py all` chạy hết 0,12 giây, ra pass^3 = 0,925, khớp số đã ghi cho commit đó. Tính cả thao tác git và đọc kết quả thì dưới 5 phút. Phần dọn hậu quả ở bước 5 chưa diễn tập vì lab không có hệ thống phiếu thật.

## Quyết định cổng

- `results/cp5_readiness.json`: `READY`, không quy tắc nào bị chặn (G0–G7 đều đạt) sau lần chạy `python run.py all` cuối cùng.
