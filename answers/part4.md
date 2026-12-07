# Phần 4 — Interview Questions và Code Review

## 20 câu hỏi

1. **Test Pyramid.** Đáy là unit, giữa là integration hoặc service/API, đỉnh là UI/end-to-end. Unit test nên nhiều nhất vì rẻ, chạy nhanh và khoanh lỗi sát hàm. EduParking kiểm trực tiếp `parking_fee` ở từng biên, còn một kiểm thử xuyên tầng có thể kiểm giao dịch giữ xe từ màn hình đến sổ doanh thu.
2. **Ice-cream Cone.** Đây là cơ cấu kiểm thử dồn nhiều ca lên UI/end-to-end và có ít ca unit. Chạy chậm, kết quả dễ dao động vì phụ thuộc trình duyệt và dịch vụ. Một ca checkout trên màn hình đỏ có thể do giao diện, truyền dữ liệu, tra biển hoặc tính phí nên mất thời gian khoanh vùng.
3. **Unit, API và UI test.** Unit gọi trực tiếp `parked_hours(T, T+60 phút)` và kiểm 1 giờ. API test giả định EduParking có endpoint checkout, gửi yêu cầu HTTP và kiểm status, mã lỗi hoặc JSON phí. UI test giả định có giao diện thu phí, thao tác nhập biển, giờ ra rồi kiểm màn hình hiện đúng tiền. Bài hiện tại gọi hàm và lớp trực tiếp.
4. **AAA và một Act.** Arrange chuẩn bị dữ liệu, Act gọi thao tác mục tiêu, Assert kiểm kết quả. Ca trùng xe đưa A vào trong Arrange, gọi lại một lần trong Act và kiểm lỗi/state trong Assert. Một Act giúp lỗi trỏ vào đúng hành vi và tránh lệnh đứng trước kết thúc ca sớm.
5. **Tên test.** Tên tốt cho biết tình huống và kết quả, đồng thời phù hợp quy ước reporter. Có thể đổi `test1` thành `test_edge_exit_after_exactly_four_hours_stays_in_motorbike_package` và `test_ok` thành `test_positive_valid_plate_without_debt_can_enter`.
6. **Sau assertion FAIL.** Assertion sai làm phát sinh `AssertionError` nên các dòng tiếp theo trong thân ca bị bỏ qua khi lỗi thoát ra. Pytest vẫn chạy teardown của ca đã setup thành công và tiếp tục ca khác theo cấu hình mặc định. Nếu assertion phí trả về đỏ, assertion state bên dưới chưa chạy, nên cần đọc đủ output và tái hiện khi phân tích defect.
7. **Float và tiền.** Nhiều tỉ số thập phân được lưu dưới dạng nhị phân gần đúng. Hai đường tính tương đương có thể khác vài chữ số cuối. So `occupancy_rate(1, 3)` bằng `pytest.approx(33.333333, rel=0, abs=1e-6)`. Tiền đồng dùng số nguyên theo đơn vị đồng. Nếu cần phần lẻ và quy tắc làm tròn tiền tệ, dùng `Decimal` với quy tắc làm tròn đã chốt.
8. **`pytest.raises` và `match`.** `raises(ValueError)` kiểm kiểu hoặc kiểu con. `match="^LOT_FULL$"` yêu cầu thêm thông điệp khớp toàn chuỗi. Ca bãi vừa đầy vừa trùng biển có thể ném `ValueError` ở cả hai nhánh, nên phải khớp `LOT_FULL` để bắt lỗi thứ tự.
9. **`assert x is True` và `assert x`.** `is True` kiểm đồng nhất với đối tượng boolean `True`. `assert x` kiểm truthiness, nên số `1` hoặc chuỗi có nội dung cũng qua. Ca biển hợp lệ dùng truthiness để diễn đạt điều kiện được chấp nhận. Nếu kiểu trả về là một phần của giao diện đã cam kết, có thể kiểm kiểu boolean nghiêm ngặt.
10. **Setup và teardown.** Pytest gọi `setup_method` trước từng ca trong lớp và `teardown_method` sau ca, kể cả thân test FAIL nếu setup đã thành công. Mỗi dòng parametrize là một ca. Lệnh `--setup-show` của suite v2 ghi 30 SETUP và 30 TEARDOWN cho `ParkingLot`. Hàm thuần chiếm 44 ca và không cần setup lớp.
11. **Isolation.** Mỗi ca tự chuẩn bị dữ liệu và cho cùng kết quả khi chạy riêng, chạy chung hoặc đảo thứ tự. Một dấu hiệu mất isolation là kiểm tra bãi trống PASS khi chạy riêng nhưng FAIL sau test check-in. Suite v2 chạy đảo ngược vẫn 74 PASS.
12. **Parametrize và vòng lặp.** Parametrize tạo node ID, kết quả và thông báo lỗi riêng cho mỗi bộ dữ liệu. Với một vòng `for` trong ca, lỗi ở lần lặp đầu có thể ngăn kiểm các mục còn lại. Ca REQ-03 có kết quả riêng cho 16, 17 và 18 giờ.
13. **Positive, negative, edge với `parking_fee`.** Positive chọn input hợp lệ đại diện, như CAR 6 giờ → 60.000. Negative chọn input bị bác bỏ, như TRUCK → `INVALID_VEHICLE`. Edge chọn sát ranh giới, như CAR 19/20/21 giờ → 190.000/200.000/200.000. Biên cũng có thể rơi ở phía không hợp lệ.
14. **Boundary Value Analysis và Equivalence Partitioning.** EP chia input theo hành vi kỳ vọng, như CAR hợp lệ, MOTORBIKE hợp lệ và loại ngoài danh mục. BVA ưu tiên sát điểm đổi hành vi, như 1/2/3 giờ quanh mép gói CAR, hoặc 99.999/100.000/100.001 quanh ngưỡng nợ. Chọn đại diện mỗi nhóm rồi bổ sung giá trị sát biên cho hiệu quả.
15. **State khi từ chối.** Một ngoại lệ đúng vẫn có thể để lại thay đổi sai. v1 báo `ALREADY_INSIDE` đúng nhưng tăng `occupied` từ 1 lên 2. So snapshot trước/sau bắt lỗi bộ đếm và giúp xác nhận `inside`, doanh thu, nợ và blacklist không bị đổi.
16. **Line và branch coverage.** Line đếm dòng thực thi đã chạy trên tổng dòng thực thi. Branch đếm các hướng chuyển điều khiển đã đi qua trên tổng nhánh. Dòng `if lost_ticket` có thể đã chạy dù suite chỉ dùng `False`. Theo `coverage.json`, mỗi bản có 56/56 dòng và 20/20 nhánh của `parking_app.py`.
17. **Giới hạn của 100% coverage.** Coverage đo thực thi. Chất lượng expected và mức đa dạng của dữ liệu quyết định test có nhìn ra kết quả sai hay không. v1 có 100% line và 100% branch nhưng vẫn có 9 FAIL, gồm ca đúng 60 phút bị tính thành 2 giờ. Một suite chỉ kiểm phí dưới trần cũng có thể chạy qua dòng áp trần mà bỏ sót M01.
18. **Killed và mutant tương đương.** Mutant bị killed khi bộ test đang xanh trên v2 phát hiện ít nhất một sai lệch thật trên bản sửa có chủ đích. Mutant tương đương cho cùng hành vi quan sát được trên toàn miền đang xét. Ví dụ đổi `self.occupied >= self.capacity` thành `self.occupied > self.capacity - 1` tương đương với sức chứa nguyên. Sáu mutant trong bài đều bị killed.
19. **FAIL do ứng dụng hay test.** Xác minh expected trực tiếp từ luật, chạy riêng ca đỏ và kiểm Arrange theo Instruction 7.1. TC-051 dùng biển hợp lệ và nợ đúng 100.000, FAIL cả khi chạy riêng v1. Expected từ từ “DƯỚI” đúng, nên lỗi thuộc điều kiện ứng dụng. Nếu viết expected hay setup sai theo đề thì sửa test dựa trên requirement.
20. **FIRST.** Fast là gọi trực tiếp hàm và lớp trong bộ nhớ. Independent là mỗi ca có bãi riêng. Repeatable là dùng timestamp cố định và cùng expected ở mọi lần chạy. Self-validating là mỗi ca có assertion để pytest tự kết luận. Timely là thiết kế dữ liệu và viết test trước khi sửa bốn defect. EduParking áp dụng cả năm qua hai lượt report trên cùng bộ test.

## 4.1 Code Interview

Các ví dụ dưới đây dùng chung phần import sau. Mỗi đoạn minh họa có thể chạy trong một tệp riêng.

```python
from datetime import datetime

import pytest

from parking_app import ParkingLot, parking_fee

IN = datetime(2026, 3, 1, 8)
PLATE = "59A-11111"
```

### A. Không bao giờ đỏ khi thiếu ngoại lệ

Nếu hàm trả bình thường, khối `except` bị bỏ qua và test kết thúc. Nếu ném `ValueError` sai thông điệp, `assert True` vẫn qua. Dùng `pytest.raises` đúng thông điệp để cả hai tình huống trên đều đỏ.

```python
def test_negative_unknown_vehicle_raises_invalid_vehicle():
    vehicle, hours = "TRUCK", 1

    with pytest.raises(ValueError, match="^INVALID_VEHICLE$"):
        parking_fee(vehicle, hours)
```

### B. Hai lệnh trong `pytest.raises`

Biển `59A-1111` thiếu một chữ số. Lệnh đầu ném `NOT_ALLOWED`, khối `raises(ValueError)` chấp nhận và lệnh thứ hai chưa chạy. Dùng biển đủ năm chữ số cuối, sức chứa 2, xếp lần vào hợp lệ vào Arrange và chỉ bọc lần vào trùng. Ca dưới kiểm riêng thông điệp. Bộ test chính còn có TC-062 kiểm state.

```python
def test_negative_duplicate_plate_raises_already_inside():
    lot = ParkingLot(2)
    lot.check_in(PLATE, "CAR", IN)

    with pytest.raises(ValueError, match="^ALREADY_INSIDE$"):
        lot.check_in(PLATE, "CAR", IN)
```

### C. Expected chép lại code

Biểu thức của đề cho đúng 9.000 ở dữ liệu 6 giờ, nhưng lặp cùng phép tính trong ứng dụng. Khi test và app chia sẻ cách hiểu sai, hai kết quả có thể trùng nhau. Tính tay từ REQ-03. Bốn giờ đầu giá 5.000, hai giờ thêm giá tổng 4.000, phí dưới trần và bằng 9.000.

```python
def test_positive_motorbike_six_hours_costs_9000():
    vehicle, hours = "MOTORBIKE", 6
    expected = 9_000

    fee = parking_fee(vehicle, hours)

    assert fee == expected
```

### D. Dùng chung dữ liệu

Lượt chạy theo thứ tự của đề trên v2 cho **1 PASS, 1 FAIL**. Sau check-in, thuộc tính lớp vẫn chứa bãi có 1 xe và ca kiểm bãi mới đỏ. Đảo thứ tự cho **2 PASS** vì ca đọc bãi chạy trước ca thay đổi state. Bản dùng `setup_method` chạy thực tế cho **2 PASS**.

```python
class TestFreshLot:
    def setup_method(self):
        self.lot = ParkingLot(1)

    def test_positive_check_in_counts_vehicle(self):
        self.lot.check_in(PLATE, "CAR", IN)

        assert self.lot.occupied == 1

    def test_positive_lot_starts_empty(self):
        occupied = self.lot.occupied

        assert occupied == 0
```
