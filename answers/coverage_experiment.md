# Thí nghiệm bổ sung — Coverage 100% và mutant bỏ trần phí

**Câu hỏi.** Bộ test có thể đi qua toàn bộ dòng và nhánh trong `parking_app.py` mà vẫn bỏ lọt lỗi không áp trần phí REQ-03/04 không?

**Thiết kế.** Đối chiếu v2 chuẩn với M01, bản sao chỉ đổi `return min(fee, cap)` thành `return fee`. Chạy hai bản với cùng tập ca ở mỗi lượt. Dùng `pytest --deselect` trên bản sao trong thư mục tạm để chọn ca. Các expected giữ nguyên. Đọc số PASS/FAIL từ JUnit và coverage của riêng `parking_app.py` từ `coverage.json`. SHA-256 của 24 tệp được bảo vệ trùng khớp trước và sau thí nghiệm, gồm mã nguồn, test, notebook và báo cáo chính thức.

## Kết quả đo

| Tập ca | v2 PASS / FAIL | M01 PASS / FAIL | Line v2 / M01 | Branch v2 / M01 | Kết luận cho M01 |
|---|---:|---:|---|---|---|
| 70 ca, bỏ TC-028, TC-029, TC-038, TC-072 | 70 / 0 | 70 / 0 | 100% cả hai (56/56) | 100% cả hai (20/20) | Survived, exit 0 |
| 72 ca, chạy lại với TC-028 và TC-038 | 72 / 0 | 70 / 2 | 100% cả hai (56/56) | 100% cả hai (20/20) | Killed, exit 1 |
| 74 ca, chạy đủ suite | 74 / 0 | 70 / 4 | 100% cả hai (56/56) | 100% cả hai (20/20) | Killed, exit 1 |

Cả sáu lượt đều đạt **100% line và 100% branch**, không có ca bị skip hoặc lỗi setup. Tập 70 ca vẫn có MOTORBIKE 16 giờ (29.000 đ) và CAR 20 giờ (đúng trần 200.000 đ). Với hai input đó, phí có trần và phí bỏ trần bằng nhau. Dòng áp trần của v2 vẫn được thực thi, còn quyết định chọn số nhỏ hơn diễn ra bên trong `min`, nên coverage nhánh của module không đo được việc kết quả có thực sự bị giới hạn.

| Ca FAIL trên M01 | Input | Expected theo REQ | Actual từ assertion |
|---|---|---:|---:|
| TC-028 | MOTORBIKE 17 giờ | 30.000 đ | 31.000 đ |
| TC-038 | CAR 21 giờ | 200.000 đ | 210.000 đ |
| TC-029 | MOTORBIKE 18 giờ | 30.000 đ | 33.000 đ |
| TC-072 | CAR 21 giờ 15 phút, mất vé | 250.000 đ | 270.000 đ |

Hai ca TC-028 và TC-038 đủ để phát hiện M01 và chỉ rõ biểu giá nào sai. TC-029 kiểm xe máy vẫn giữ trần ở giờ tiếp theo. TC-072 kiểm lỗi xuất hiện ở phí check-out khi cộng phụ thu mất vé. Có thể đối chiếu expected và kết quả v1/v2 tại [bảng truy vết](traceability.md).

## Tái lập

Chạy khối sau từ thư mục Lab3 bằng Python đã cài `pytest` và `pytest-cov` theo notebook. Mỗi lượt in kết quả pytest cùng số dòng và nhánh đã chạy.

```bash
python - <<'PY'
import json
import os
from pathlib import Path
from shutil import copyfile
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path.cwd()
source = (root / "parking_app.py").read_text(encoding="utf-8")
original = "return min(fee, cap)"
assert source.count(original) == 1
test_files = ("test_functions.py", "test_parking.py")
excluded = (
    "test_functions.py::TestReq03MotorbikeFee::test_edge_motorbike_package_and_cap[17-30000]",
    "test_functions.py::TestReq03MotorbikeFee::test_edge_motorbike_package_and_cap[18-30000]",
    "test_functions.py::TestReq04CarFee::test_edge_car_package_and_cap[21-200000]",
    "test_parking.py::TestReq12LostTicket::test_positive_lost_ticket_surcharge_is_added_to_capped_car_fee",
)
selections = (("70 ca", excluded), ("72 ca", (excluded[1], excluded[3])), ("74 ca", ()))
env = os.environ | {"PYTHONDONTWRITEBYTECODE": "1", "PYTEST_ADDOPTS": "",
                    "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"}
for label, deselected in selections:
    for variant, code in (("v2", source), ("M01", source.replace(original, "return fee", 1))):
        with TemporaryDirectory(prefix="eduparking-m01-") as directory:
            work = Path(directory)
            (work / "parking_app.py").write_text(code, encoding="utf-8")
            for name in test_files:
                copyfile(root / name, work / name)
            run = subprocess.run(
                [sys.executable, "-m", "pytest", "-p", "pytest_cov", "-p", "no:cacheprovider",
                 "-q", "--tb=short", "--cov=parking_app", "--cov-branch",
                 "--cov-report=json:coverage.json", "--junitxml=junit.xml",
                 *(f"--deselect={node}" for node in deselected), *test_files],
                cwd=work, env=env, capture_output=True, text=True,
            )
            print(f"\n{label} — {variant}, exit {run.returncode}\n{run.stdout}")
            assert run.returncode in (0, 1), run.stderr
            coverage = json.loads((work / "coverage.json").read_text(encoding="utf-8"))
            stats = coverage["files"]["parking_app.py"]["summary"]
            print("Dòng", stats["covered_lines"], "/", stats["num_statements"])
            print("Nhánh", stats["covered_branches"], "/", stats["num_branches"])
PY
```
