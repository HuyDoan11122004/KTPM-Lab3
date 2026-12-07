# STLab03 – EduParking

Bài thực hành **Unit Testing & Assertions** cho ứng dụng quản lý bãi giữ xe EduParking. Bộ test dùng pytest để kiểm tra định dạng biển số, thời lượng và phí gửi xe, điều kiện check-in, cùng trạng thái và doanh thu sau check-out.

Quy trình của lab đi từ yêu cầu và dữ liệu kiểm thử đến báo cáo v1, phân tích defect, sửa ứng dụng và chạy hồi quy trên v2. Cả hai phiên bản dùng cùng một bộ test.

## Kết quả kiểm thử

| Phiên bản | Số ca | PASS | FAIL | BLOCKED | Traceability | Line coverage | Branch coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| v1 nguyên bản | 74 | 65 | 9 | 0 | 12/12 | 100% | 100% |
| v2 sau khi sửa | 74 | 74 | 0 | 0 | 12/12 | 100% | 100% |

Bộ test gồm **19 positive, 23 negative và 32 edge**. V1 có 9 ca FAIL thuộc 4 defect. Khi chạy trên từng bản đột biến của v2, bộ test phát hiện **6/6 mutant**. [So sánh v1–v2](answers/regression.md) · [Kết quả mutation testing](answers/mutants.md)

## Chạy kiểm thử

Mở Terminal tại thư mục gốc của dự án. Các kết quả đã lưu được tạo bằng Python 3.13.9 và pytest 8.4.2. Trên macOS hoặc Linux, dùng Python 3.13 để tạo môi trường riêng.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest pytest-cov pytest-html openpyxl matplotlib pandas ipykernel nbconvert
```

Kiểm thử bản v2 đang nằm trong `parking_app.py`.

```bash
PYTHONDONTWRITEBYTECODE=1 python -m pytest -q -p no:cacheprovider test_functions.py test_parking.py
```

Kết quả dự kiến là **74 passed**. Để tái hiện v1, sao chép ứng dụng nguyên bản và bộ test vào thư mục tạm rồi chạy cùng lệnh kiểm thử ở đó.

```bash
EDU_V1_DIR="$(mktemp -d)"
cp parking_app_v1.py "$EDU_V1_DIR/parking_app.py"
cp test_functions.py test_parking.py "$EDU_V1_DIR/"
(cd "$EDU_V1_DIR" && PYTHONDONTWRITEBYTECODE=1 "$VIRTUAL_ENV/bin/python" -m pytest -q -p no:cacheprovider test_functions.py test_parking.py)
```

V1 cho **9 failed, 65 passed**. Mã thoát 1 ở lượt này là kết quả dự kiến.

## Chạy notebook và xuất báo cáo

Mở [STLab03_EduParking.ipynb](STLab03_EduParking.ipynb) để xem output đã lưu. Để chạy lại, chọn kernel Python của `.venv` rồi dùng **Restart & Run All**. Notebook tạo thư mục làm việc riêng để lần lượt chạy v1, áp dụng bản sửa, chạy v2, kiểm tra mutant và nén hai bộ báo cáo. Đường dẫn thư mục được in ở cell chuẩn bị môi trường.

Mỗi bộ báo cáo có Excel với các sheet **Summary**, **Traceability**, **Execution** và **Failures**, cùng dashboard HTML, biểu đồ PNG, báo cáo pytest HTML, CSV, JUnit XML, coverage JSON và log. Để xem dashboard, mở tệp HTML trong trình duyệt từ cùng thư mục chứa `chart.png`.

| Phiên bản | Báo cáo Excel | Dashboard | Log pytest |
|---|---|---|---|
| v1 | [test_report.xlsx](reports/v1/test_report.xlsx) | [dashboard.html](reports/v1/dashboard.html) | [pytest_log.txt](reports/v1/pytest_log.txt) |
| v2 | [test_report.xlsx](reports/v2/test_report.xlsx) | [dashboard.html](reports/v2/dashboard.html) | [pytest_log.txt](reports/v2/pytest_log.txt) |

## Bốn defect đã sửa

| Defect | REQ | Phát hiện trên v1 |
|---|---|---|
| DEF-01 | REQ-02, REQ-10 | Gửi đúng số giờ tròn bị tính thêm một giờ. |
| DEF-02 | REQ-06 | Xe nợ đúng 100.000 đ vẫn được vào. |
| DEF-03 | REQ-09 | Check-in trùng ném ngoại lệ đúng nhưng làm tăng số xe. |
| DEF-04 | REQ-12 | Phí trả về có phụ thu mất vé nhưng doanh thu ghi thiếu phụ thu. |

Chi tiết từng ca tái hiện, nguyên nhân và bản sửa nằm trong [defect report](defects/defects.md).

## Tài liệu trong dự án

- [Ứng dụng v1](parking_app_v1.py), [ứng dụng v2](parking_app.py) và [công cụ sinh báo cáo](test_report.py).
- [Test hàm thuần](test_functions.py) và [test ParkingLot](test_parking.py).
- [Bảng test data](test_data/test_data.md) và [giải thích code kiểm thử](answers/part2.md).
- [Problem Solving](answers/part3.md), [Interview và Code Review](answers/part4.md) và [checklist](answers/checklist.md).

## Hai phần làm thêm

1. **Thí nghiệm M01.** Tập 70 ca đạt 100% line và branch coverage nhưng vẫn bỏ lọt mutant bỏ trần. Hai ca vượt trần được thêm lại đã phát hiện lỗi. [Kết quả đo và lệnh tái lập](answers/coverage_experiment.md)
2. **Bảng truy vết.** Đối chiếu 26 ca đại diện cho đủ 12 REQ, gồm cả 9 ca FAIL trên v1, với dữ liệu kiểm thử, kết quả hai phiên bản và defect. [Bảng truy vết](answers/traceability.md)
