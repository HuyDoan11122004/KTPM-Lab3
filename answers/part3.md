# Phần 3 — Problem Solving

Các tình huống đổi nghiệp vụ dưới đây dùng expected đề xuất theo từng quyết định của BA/PO. “Ca hồi quy” chỉ test có trong bộ EduParking đã chạy. Thời gian và biển số của các ví dụ là dữ liệu tổng hợp.

## 3.1 Miễn phí 15 phút đầu

- **Nguyên nhân và rủi ro.** REQ-02 hiện làm tròn tối thiểu một giờ. Nếu kiểm tra 15 phút sau bước này, cả lượt 15 phút cũng mang giá trị một giờ và bị tính phí.
- **Hàm và REQ chịu ảnh hưởng.** `check_out` (REQ-10/12) phải nhìn thời lượng thô. `parked_hours` (REQ-02) và `parking_fee` (REQ-03/04) dùng để tính phần có phí.
- **Thay đổi và câu hỏi BA/PO.** Xác thực giờ ra trước, xét miễn phí với thời lượng ≤ 15 phút, sau đó tính giờ và áp trần cho phần phí gửi. Cộng phụ thu mất vé sau khi tính phí gửi nếu BA/PO xác nhận phụ thu vẫn áp dụng. Hỏi khi vượt 15 phút thì tính toàn lượt hay trừ 15 phút đầu, và thiết bị có ghi giây hay chỉ phút.
- **Test case và expected/evidence.** Dùng CAR, doanh thu ban đầu 0. Mỗi lượt thành công phải xóa xe và giảm `occupied` đúng 1. So sánh cả phí trả về và doanh thu sau lượt.

| Thời lượng / dữ liệu | Expected theo quyết định |
|---|---|
| 14:59 / 15:00 / 15:01, vé còn, với đồng hồ chính xác đến giây | 0 / 0 / 20.000 đ trong cả hai cách tính. Nếu độ chính xác là phút, dùng thêm 14 / 15 / 16 phút để kiểm cùng biên. |
| 2 giờ 1 phút, vé còn | Tính toàn lượt: 3 giờ → 30.000 đ. Trừ 15 phút: 1 giờ 46 phút → 2 giờ → 20.000 đ. |
| 21 giờ, vé còn | Cả hai cách đều đạt trần CAR 200.000 đ. |
| Đúng 15 phút, mất vé | 50.000 đ nếu chỉ miễn phí gửi. 0 đ nếu chính sách miễn toàn bộ phí cho lượt đủ điều kiện. |
| Giờ ra trước giờ vào 1 giây | `INVALID_TIME`. Giữ nguyên xe, số xe và doanh thu. |

## 3.2 Biển số gõ chữ thường

- **Nguyên nhân và rủi ro.** REQ-01 nói rõ ký tự trong mẫu là chữ hoa. Đề chưa quy định tầng nhập liệu có chuẩn hóa hay không. Nếu hai đầu dùng khóa khác nhau, xe có thể đã được ghi nhận nhưng check-out không tìm thấy.
- **Hàm và REQ chịu ảnh hưởng.** `is_valid_plate` (REQ-01), `can_enter`/`check_in` (REQ-06/07), `check_out` (REQ-10/11) và tra khóa trong nợ, blacklist, kiểm trùng (REQ-09).
- **Thay đổi và câu hỏi BA/PO.** Giữ mẫu chữ hoa ở API nếu BA/PO chọn từ chối. Nếu chấp nhận chữ thường, chuẩn hóa tại biên nhập và dùng đúng một khóa hoa ở cả hai chiều, kể cả tra nợ và blacklist. Hỏi có chấp nhận khoảng trắng đầu/cuối hay chỉ đổi hoa thường.
- **Test case và expected/evidence.** So thông điệp lỗi hoặc phí, khóa lưu trong `inside`, số xe và doanh thu.

| Quyết định | Dữ liệu | Expected |
|---|---|---|
| Từ chối chữ thường | Check-in `59a-12345` | `NOT_ALLOWED`. Bãi và doanh thu giữ nguyên. Bộ test hiện tại đã kiểm. |
| Từ chối chữ thường | Đã vào với `59A-12345`, yêu cầu ra bằng `59a-12345` | `NOT_INSIDE`. Khóa hoa còn, không tăng doanh thu. |
| Chuẩn hóa | Nhập `59a-12345` lúc vào, `59A-12345` lúc ra sau 30 phút bằng MOTORBIKE | Lưu khóa hoa, check-out 5.000 đ, xóa khóa hoa, doanh thu tăng 5.000 đ. |
| Chuẩn hóa | Blacklist có `59A-12345`, nhập `59a-12345` | `NOT_ALLOWED`, giữ nguyên snapshot. |

## 3.3 Check-out với giờ ra sai

- **Nguyên nhân và rủi ro.** Đồng hồ lệch tạo thời lượng âm. Nếu xóa xe hoặc thu tiền trước khi tính giờ, giao dịch bị từ chối vẫn có thể làm mất vé đang hoạt động hoặc lệch doanh thu.
- **Hàm và REQ chịu ảnh hưởng.** `parked_hours` chịu REQ-02, `check_out` bảo toàn trạng thái của REQ-10/12.
- **Thay đổi dự kiến.** Tính giờ và xác định toàn bộ số tiền trước khi ghi doanh thu, xóa xe và giảm `occupied`. Cho phép nhân viên sửa giờ ra và gửi yêu cầu lại với cùng biển.
- **Test case và expected/evidence.**

| Dữ liệu | Expected và phép kiểm |
|---|---|
| A MOTORBIKE vào 08:00, ra 07:59:59 | `INVALID_TIME`. Snapshot giữ nguyên, gồm A trong `inside`, `occupied=1`, doanh thu 0. Đây là ca hồi quy `test_negative_earlier_exit_time_keeps_vehicle_and_revenue`. |
| A và B đang ở bãi, B có giờ ra sai, mất vé và đã có doanh thu cũ 20.000 | `INVALID_TIME`. Cả hai xe còn, `occupied=2`, doanh thu vẫn 20.000 và chưa ghi phụ thu. |
| Sau yêu cầu giờ sai của A, kiểm tra lại A ra lúc 08:30 | Trong Arrange, xác nhận yêu cầu trước thất bại. Act là lần gửi lại. Phí 5.000 đ, doanh thu tăng đúng 5.000 đ, A được xóa và số xe giảm đúng 1. |

## 3.4 Test phụ thuộc thứ tự

- **Nguyên nhân và rủi ro.** Một test thay đổi `ParkingLot` dùng chung, biến lớp hoặc dữ liệu nợ giữa các test. Suite có thể báo xanh do một test tình cờ chuẩn bị dữ liệu thay test khác.
- **Hàm chịu ảnh hưởng.** `setup_method`/`teardown_method` của test cùng `check_in`, `check_out` và các trường mutable của `ParkingLot`.
- **Thay đổi dự kiến.** Ghi thứ tự bằng `pytest -vv`, chạy riêng test đỏ bằng node ID, rồi chạy test đó cùng từng nhóm ca đứng trước theo thứ tự đã ghi. Thu hẹp tập ca gây lỗi, thử đảo thứ tự và log snapshot đầu ca. Tạo `ParkingLot` mới mỗi case. Dùng giờ cố định và tạo dữ liệu mutable cục bộ.
- **Test case và expected/evidence.**

| Dữ liệu | Expected và phép kiểm |
|---|---|
| Chạy riêng ca bãi mới trống, sau đó chạy ngay sau ca check-in thành công | Ca bãi mới trống vẫn PASS với `occupied=0`, `inside={}` và doanh thu 0. Mẫu class D dùng chung state làm lần chạy ghép đỏ. |
| Hai test cùng dùng A, ca thứ nhất thêm A vào blacklist, ca thứ hai kiểm bãi mới cho A vào | Chạy hai thứ tự đều PASS và trả cùng kết quả cho từng node ID. A ở bãi thứ hai chưa bị blacklist. |
| Toàn bộ suite v2 theo thứ tự đảo ngược | Trạng thái từng node ID bằng lần chuẩn. Notebook lưu kết quả lần chạy đảo. |

## 3.5 Đổi giá giữ xe CAR

- **Nguyên nhân và rủi ro.** Thay cả giá gói và trần có thể làm sai điểm chạm trần, doanh thu và phụ thu. Xe vào trước giờ đổi giá có thể bị tính bất ngờ.
- **Hàm và REQ chịu ảnh hưởng.** Cập nhật REQ-04 và dữ liệu CAR của `parking_fee`. `check_out` ảnh hưởng gián tiếp tới REQ-10/12. Giữ các ca REQ-03 để bắt nhầm biểu giá MOTORBIKE.
- **Thay đổi và câu hỏi BA/PO.** Xác nhận phụ phí giờ thêm giữ 10.000 đ/giờ và giá có hiệu lực theo lúc vào hay lúc ra. Với giả định trong bảng là giá mới đã có hiệu lực cho toàn lượt, cập nhật bảng giá khi yêu cầu mới được chốt, cập nhật expected theo yêu cầu đó và chạy toàn suite. Nếu theo lúc vào, cần lưu hoặc tra phiên bản giá tại giờ vào.
- **Test case và expected/evidence.**

| Dữ liệu | Expected theo quy tắc mới |
|---|---|
| CAR 1 / 2 / 3 giờ | 25.000 / 25.000 / 35.000 đ. Xác nhận mép gói 2 giờ. |
| CAR 24 / 25 / 26 giờ, giả sử trần theo lượt | 245.000 / 250.000 / 250.000 đ. Số trước trần ở 25 giờ là 255.000 đ. |
| CAR 3 giờ và mất vé, doanh thu cũ 5.000 | Phí 85.000 đ, doanh thu 90.000 đ, xe bị xóa. MOTORBIKE 5 giờ vẫn 7.000 đ. |
| CAR vào trước mốc hiệu lực, ra sau mốc, tính 3 giờ | Tính theo lúc vào: 30.000 đ. Tính theo lúc ra: 35.000 đ. |

## 3.6 Gửi xe qua đêm nhiều ngày

- **Nguyên nhân và rủi ro.** REQ-03/04 nêu mức trần và chưa định nghĩa kỳ tính trần. Cách tách ngày có thể tạo chênh lệch lớn giữa một lượt xuyên ngày và nhiều khoản mỗi ngày.
- **Hàm và REQ chịu ảnh hưởng.** `parked_hours`, `parking_fee` và `check_out` theo REQ-02/03/04/10/12. Tách ngày cần cả giờ vào và giờ ra, nên thao tác định giá phải nhận các mốc này.
- **Thay đổi và câu hỏi BA/PO.** Hỏi dùng một trần/lượt hay một trần/ngày. Nếu theo ngày, chốt ngày lịch địa phương hay khối 24 giờ từ lúc vào, có đặt lại gói và làm tròn riêng từng đoạn không, có tính ngày rỗng tại đúng nửa đêm không. Bảng dùng phương án ngày lịch với gói, trần và làm tròn riêng từng đoạn, phụ thu một lần/lượt.
- **Test case và expected/evidence.** So sánh phí và phần doanh thu tăng đúng bằng phí. Mỗi check-out thành công chỉ xóa một xe.

| Dữ liệu MOTORBIKE | Trần theo lượt | Trần theo ngày lịch theo giả định trên |
|---|---:|---:|
| 01/03 00:00 → 03/03 00:00 | 30.000 | 60.000 cho hai đoạn 24 giờ, ngày 03/03 có thời lượng 0 |
| 01/03 23:30 → 02/03 15:30 | 29.000 cho đúng 16 giờ | 34.000 gồm 5.000 cho 30 phút và 29.000 cho 15 giờ 30 phút |
| Lượt 48 giờ ở dòng đầu, mất vé | 80.000 | 110.000 |

## 3.7 Report PASS 100% với traceability 9/12

- **Nguyên nhân và rủi ro.** Pass rate đếm trên các dòng thực thi. Ba REQ thiếu có thể chưa được kiểm hoặc tên lớp khiến report không nhận diện đúng. Chưa đủ bằng chứng để quyết định phát hành.
- **Hàm và REQ chịu ảnh hưởng.** `read_results` đọc lớp và tên test, `build_report` tạo Summary/Traceability. Bất kỳ REQ nghiệp vụ nào bị bỏ sót đều có rủi ro.
- **Thay đổi dự kiến.** Đề xuất điều kiện phát hành cho bài này là đủ 12/12 có test được thực thi, không `UNMAPPED`, không FAIL/BLOCKED, đạt ngưỡng số ca, coverage và mutation của đề. Xem thêm từng hàng Traceability trước khi duyệt.
- **Test case và expected/evidence.** Dùng dữ liệu báo cáo thử, kiểm Summary, Traceability, Execution và kết luận phát hành.

| Dữ liệu báo cáo thử | Expected |
|---|---|
| 1 case PASS/REQ cho REQ-01 đến 09, không có case cho REQ-10 đến 12 | Pass rate 100%, `req_covered=9/12`, ba dòng `NOT TESTED`, chặn phát hành. |
| 1 case PASS/REQ cho 12 REQ, cộng 1 case PASS từ lớp `TestParking` | Pass rate 100%, `req_covered=12/12`, dòng Execution có `UNMAPPED`, chặn phát hành. |
| 1 case/REQ, 11 PASS và 1 SKIP | 11 PASS, 1 BLOCKED, pass rate 91,7%, `req_covered=12/12` theo reporter hiện tại, chặn phát hành. |

## 3.8 Coverage 100% với mutant bỏ mức trần còn sống

- **Nguyên nhân và rủi ro.** Một test dưới trần có thể thực thi dòng áp trần nhưng nhận cùng số tiền với phiên bản bỏ trần. Thiếu expected trên trần khiến lỗi tính phí quá mức lọt qua.
- **Hàm và REQ chịu ảnh hưởng.** `parking_fee` theo REQ-03/04 và phí/doanh thu qua `check_out` theo REQ-10/12.
- **Thay đổi dự kiến.** Dùng ca ngay dưới và ngay trên trần ở cả hai loại xe, với expected suy từ biểu giá và trần. Chạy lại v2 chuẩn rồi chạy từng mutant trong thư mục tạm.
- **Test case và expected/evidence.** Hai nhóm ca dưới đây đã có trong suite. Bảng mutant ghi kết quả chạy và node ID bị bắt.

| Input | Expected v2 | Nếu bỏ trần |
|---|---:|---:|
| MOTORBIKE 16 / 17 giờ | 29.000 / 30.000 | 29.000 / 31.000. Ca 17 giờ FAIL. |
| CAR 19 / 20 / 21 giờ | 190.000 / 200.000 / 200.000 | 190.000 / 200.000 / 210.000. Ca 21 giờ FAIL. |
| CAR gửi 21 giờ 15 phút, mất vé | Phí và doanh thu tăng 250.000 | 270.000, gồm phí chưa giới hạn 220.000 và phụ thu 50.000. |
