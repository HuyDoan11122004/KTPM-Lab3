# Phần 2.2 — Giải thích code và Test Report

1. **Biên phí REQ-03.** Trong `TestReq03MotorbikeFee.test_edge_motorbike_package_and_cap`, 4 là giờ cuối gói 5.000 đ, 5 là giờ đầu phụ thu, tổng 7.000 đ. Đến 16 giờ, 12 giờ thêm × 2.000 đ cùng phí gói thành 29.000 đ. Đến 17 giờ, 13 giờ thêm tạo phí 31.000 đ trước giới hạn, nên expected là 30.000 đ. Bảng test data còn có 3 và 18 giờ hai phía.
2. **Hai ca REQ-09.** TC-061 chỉ kiểm `ALREADY_INSIDE`, vì vậy vẫn PASS trên v1. TC-062 kiểm ngoại lệ và `occupied=1`, tiếp đó đối chiếu toàn bộ snapshot nếu bộ đếm đúng. Nó FAIL trên v1 ở `occupied=2`. Hai kết quả cho thấy hệ thống từ chối đúng mã lỗi nhưng ghi sai số xe.
3. **Số lần setup.** Chạy `python -m pytest test_functions.py test_parking.py --setup-show -q -p no:cacheprovider` trên v2. Trong output, dòng `SETUP` hoặc `TEARDOWN` chứa `_xunit_setup_method_fixture_` tương ứng với cơ chế xUnit mà pytest tự quản lý. Notebook đếm được **30 SETUP, 30 TEARDOWN**, và kết quả **74 PASS**. Mỗi ca trong `test_parking.py` có một lần kể cả ca parametrize. Các ca ở `test_functions.py` không dùng setup lớp.
4. **FAIL và BLOCKED.** `read_results` ưu tiên phần tử `<failure>` thành FAIL. Nếu không có phần tử đó, `<error>` hoặc `<skipped>` thành BLOCKED. Còn lại là PASS. Nếu `setup_method` ném lỗi trong vòng đời của một ca, JUnit có thể ghi `<error>`. Nếu một ca bị skip, JUnit ghi `<skipped>`. Cả hai lượt thực tế có 0 BLOCKED. Nếu pytest dừng do lỗi cấu hình với exit code ngoài 0 và 1, `run_pytest` dừng tạo report.
5. **Công thức Summary.** `pass_rate_%` lấy 100 × số PASS chia tổng số dòng testcase, làm tròn một chữ số thập phân. v1 là 65/74 → 87,8%, v2 là 74/74 → 100,0%. `req_covered` đếm các ID requirement khác nhau có xuất hiện trong Execution và có trong `REQUIREMENTS`, rồi chia 12. FAIL/BLOCKED vẫn có thể được tính vào độ phủ requirement, nên phải xem thêm trạng thái traceability. Cả hai lần đều 12/12.

## AAA, assertion và parametrize

Trong ca `test_positive_lost_ticket_adds_surcharge_to_fee_and_prior_revenue`, Arrange tạo doanh thu 20.000 từ lượt CAR và ghi nhận MOTORBIKE. Act là một lần `check_out` mất vé. Assert so phí 55.000 và snapshot với doanh thu 75.000, `occupied=0` và `inside={}`.

| Assertion | Ví dụ trong bộ test |
|---|---|
| Equality | So phí MOTORBIKE ở 17 giờ với 30.000. |
| Boolean | `assert valid` với biển chuẩn, `assert not valid` với biển sai mẫu. |
| Approx | So 1/3 sức chứa với 33,333333% và sai số tuyệt đối `1e-6`. |
| Raises với match | `pytest.raises(ValueError, match="^LOT_FULL$")` phân biệt lỗi bãi đầy với lỗi trùng biển. |

Parametrize tách ca theo dữ liệu ngay khi pytest thu thập. `test_edge_around_whole_hours` sinh năm ca có ID riêng. v1 đỏ ở `exactly-1h` và `exactly-2h`, ba ca cùng hàm còn lại PASS. `ParkingCase.setup_method` tạo bãi mới từng ca và `teardown_method` bỏ tham chiếu tới bãi đó. Toàn suite v2 được chạy theo thứ tự đảo ngược và vẫn cho 74 PASS.
