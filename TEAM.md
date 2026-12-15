# Thành viên và phân công · Day 28 Track 3

- Tên nhóm: Solo
- Mã nhóm (ghi giống hệt trong `TEAM.txt`): SOLO-2A202603637

| Họ và tên | MSHV | Vai | Phần việc |
| --- | --- | --- | --- |
| Nguyễn Minh Thông | 2A202603637 | P1–P5 | Cả 5 vai: `starter/` (CP1–CP5), sửa `product/` (B1–B5, ca biên, ST2), hồ sơ, demo |

> Làm solo (1 người kiêm P1–P5). `python run.py check CP0` và `submit-check` vì thế luôn báo CHƯA ĐẠT ở dòng "≥ 3 thành viên kèm MSHV": regex của `run.py` cần ít nhất 3 dòng và MSHV toàn chữ số, còn MSHV thật là `2A202603637` (có chữ `A`). MSHV ghi đúng như thật, không thêm thành viên giả. Phân tích cá nhân ở `submission/INDIVIDUAL/2A202603637.md`; chữ số cuối là 7 → lát cắt `new_policy` (B3).

| Mã | Vai | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng hợp đồng | CP1 (15–55′) | `starter/contracts.py`; mỗi ranh giới có ca đúng, thiếu, độc |
| P2 | Trưởng đo | CP2, CP4 so cặp | `starter/full_chain.py`, `starter/compare.py`; mọi số có k, n, CI |
| P3 | Trưởng quy lỗi | CP3 (90–125′) | `starter/attribution.py`; bảng nhãn trước/sau, lý do chọn chỗ sửa |
| P4 | Trưởng sửa sản phẩm | CP4 (125–170′) | `product/*.py`; mỗi lỗi một commit, chạy lại `all` sau mỗi lỗi |
| P5 | Trưởng hồ sơ và demo, điều phối | CP0, CP5, CP6 | `starter/readiness.py`, `READINESS.md`, `DEMO_SCRIPT.md`; giữ giờ và tag |

Nhóm 4 người: P2 kiêm P5. Nhóm 3 người: P1 kiêm P3, P2 kiêm P5. Ở CP4, cả nhóm cùng đọc bảng quy lỗi; P4 sửa, một người khác đọc lại diff trước khi commit.

Điền tệp này trước phút 15. Cột MSHV chỉ ghi chữ số: `submit-check` dùng nó để tìm `submission/INDIVIDUAL/<MSHV>.md` của từng người, và chữ số cuối chọn lát cắt phân tích cá nhân.
