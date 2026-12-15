# Code thật lấy từ các lab trước (ST1)

Chép **nguyên byte** từ repo của chính tôi, không sửa dòng nào, để adapter chạy được trên máy coach mà không cần clone các repo kia. Mọi chỗ khác biệt với Lab 28 đều xử lý ở `stretch/my_product/`, không sửa trong `vendor/`.

| Tệp ở đây | Nguồn (repo · commit · đường dẫn) | sha256 |
| --- | --- | --- |
| `lab24_resilience.py` | `ToyzZone/K5-L3A-Track3-Day24-NguyenMinhThong-2A202603637-MCP-A2A-AI-Gateway` · `ceffa5b` · `src/student_agent/resilience.py` | `5df0e219812f7fa87e415f42b194d8c744f3b7bc63fc89e16847621ff153c9ac` |
| `lab25_parsing.py` | `ToyzZone/K5-L3A-Track3-Day25-Solo-VisionAgent` · `cca3e25` · `src/lab25/parsing.py` | `8dc528af3bd618f7b1de905742158a5771742ff9d96f7efb44a7451e16dd89e2` |
| `lab25_converter.py` | `ToyzZone/K5-L3A-Track3-Day25-Solo-VisionAgent` · `cca3e25` · `submission/converter.py` | `5640c0de4c60800b46e84c190a3ef6ab5be1a2d8cd8e436303325bfd80009be4` |
| `lab26_knowledge.py` | `ToyzZone/K5-L3A-Track3-Day26-NguyenMinhThong-2A202603637-VoiceAgent` · `76d3401` · `src/voice_agent/knowledge.py` | `44de592073615e38d16bd986b9e79989ca1cf4579da991334130b171e4ae4245` |

Kiểm lại: `shasum -a 256 stretch/vendor/lab2*.py`.

`lab24_resilience.py` import `httpx2` và `mcp.shared.exceptions.MCPError`, nhưng chỉ dùng chúng để so kiểu ngoại lệ trong `classify`. ST1 không nói chuyện với máy chủ MCP thật, nên `stretch/my_product/act.py` chỉ dựng lớp giả cho đúng các tên đó khi máy chưa cài gói tương ứng.
