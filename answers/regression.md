# So sánh Test Report v1 và v2

Số liệu lấy từ hai báo cáo của cùng lượt chạy notebook đã lưu. Mỗi bản dùng cùng một bộ 74 ca gồm 19 positive, 23 negative và 32 edge. Pytest thực thi 42 hàm test, trong đó 16 hàm dùng parametrize. Mỗi REQ có ít nhất 3 ca trong lượt này. Cả hai báo cáo không có UNMAPPED.

| Chỉ số | v1 nguyên bản | v2 sau sửa |
|---|---:|---:|
| Executed | 74 | 74 |
| PASS | 65 | 74 |
| FAIL | 9 | 0 |
| BLOCKED | 0 | 0 |
| Pass rate | 87,8% | 100,0% |
| Traceability | 12/12 | 12/12 |
| Line `parking_app.py` | 56/56 (100%) | 56/56 (100%) |
| Branch `parking_app.py` | 20/20 (100%) | 20/20 (100%) |

| REQ có FAIL ở v1 | Số FAIL v1 | PASS ở v2 | Defect |
|---|---:|---:|---|
| REQ-02 | 2 | 9/9 | DEF-01 |
| REQ-06 | 2 | 8/8 | DEF-02 |
| REQ-09 | 1 | 3/3 | DEF-03 |
| REQ-10 | 1 | 4/4 | DEF-01 |
| REQ-12 | 3 | 4/4 | DEF-04 |

## Dấu vết mã nguồn

Notebook đo SHA-256 của hai file test trước báo cáo v1 và trước báo cáo v2. Hai lần đo trùng khớp, và toàn bộ 74 dòng khớp theo test ID, REQ, loại và tên test.

| Tệp | SHA-256 giống nhau trong v1 và v2 |
|---|---|
| `test_functions.py` | `857c5d2e3173564f27fcbfa194d83255148db753f501d4163ad181561f6a694d` |
| `test_parking.py` | `bf699a4a69e13768f72bc6919908208c133c8de6662ca332bd8968dacdd03509` |

Hash của ứng dụng trước báo cáo v1 bằng hash bản sao `parking_app_v1.py` là `64823d5e7b09fdd3a095f39f05ca75dd4f0a44286440516818941fc7ff38c271`. Ca kiểm loại xe khi check-in nằm trong `test_parking.py` để dùng chung setup cho state. Tên lớp vẫn ánh xạ đúng REQ-04.

Báo cáo Excel giữ định dạng theo Instruction 6.2. Một số mô tả dài hiển thị một phần khi mở theo độ rộng mặc định của mẫu. Có thể xem nguyên mô tả trong thanh công thức, dashboard hoặc dữ liệu chi tiết trong CSV và JUnit XML.

[Dashboard v1](../reports/v1/dashboard.html) · [Dashboard v2](../reports/v2/dashboard.html) · [Defect report](../defects/defects.md) · [Mutation testing](mutants.md)
