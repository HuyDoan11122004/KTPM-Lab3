# Bảng test data EduParking

Expected lấy từ Assignment 1.2. Phí và doanh thu tính bằng đồng. Trong bảng, A là `59A-12345`, B là `51B-54321` và T là 08:00 ngày 01/03/2026. Bãi mặc định có 2 chỗ. Mỗi cặp giá trị ngăn bằng dấu `/` ánh xạ theo thứ tự. Với thao tác bị từ chối, “giữ nguyên” đối chiếu snapshot của `occupied`, `inside`, `revenue`, `debts`, `blacklist` và `capacity`. So khớp thông điệp ngoại lệ toàn chuỗi.

| REQ | Loại | Input | Expected | Suy ra từ requirement | Assertion |
|---|---|---|---|---|---|
| REQ-01 | positive | `59A-12345` / `51B-54321` | true / true | Đủ 2 số, chữ hoa, gạch và 5 số | Boolean |
| REQ-01 | negative | Rỗng / `59a-12345` / `59A12345` / `59A-1234` / `59A-123456` | false cho từng chuỗi | Lần lượt thiếu toàn bộ, sai hoa, thiếu gạch, thiếu hoặc thừa số cuối | Boolean |
| REQ-01 | edge | `00A-00000` / `99Z-99999` | true / true | Hai đầu miền ký tự của mẫu | Boolean |
| REQ-02 | positive | T → T+30 phút / 90 phút | 1 / 2 giờ | Quy tắc làm tròn lên cho phần giờ lẻ | Equality |
| REQ-02 | negative | T → T−1 phút / T−1 giây | `INVALID_TIME` | Giờ ra trước giờ vào | Raises + match |
| REQ-02 | edge | T → T+0 / 59 phút 59 giây / 60 phút / 60 phút + 1 µs / 120 phút | 1 / 1 / 1 / 2 / 2 giờ | Tối thiểu 1 giờ, biên dưới/đúng/trên một giờ và thêm một mốc giờ tròn | Equality |
| REQ-03 | positive | MOTORBIKE 2 / 6 giờ | 5.000 / 9.000 | 2 giờ trong gói. 6 giờ gồm gói 5.000 và 2 giờ thêm × 2.000 | Equality |
| REQ-03 | negative | MOTORBIKE −1 / 0 giờ | `INVALID_HOURS` | Cả hai dưới 1 giờ | Raises + match |
| REQ-03 | edge | MOTORBIKE 1 / 3 / 4 / 5 giờ | 5.000 / 5.000 / 5.000 / 7.000 | 1 giờ là đầu miền hợp lệ. 3 và 4 trong gói. 5 cộng 2.000 | Equality |
| REQ-03 | edge | MOTORBIKE 16 / 17 / 18 giờ | 29.000 / 30.000 / 30.000 | Phí trước giới hạn là 29.000 / 31.000 / 33.000. Hai giá trị sau áp trần | Equality |
| REQ-04 | positive | CAR 6 / 10 giờ | 60.000 / 100.000 | Gói 20.000, thêm 4 / 8 giờ × 10.000 | Equality |
| REQ-04 | negative | `parking_fee("TRUCK", 1)` | `INVALID_VEHICLE` | TRUCK ngoài hai loại được liệt kê | Raises + match |
| REQ-04 | negative | A đã ở bãi đầy 1/1, đủ điều kiện vào, gọi check-in A với TRUCK | `INVALID_VEHICLE`, state giữ nguyên | Kiểm loại xe trước sức chứa và trùng biển | Raises + match, equality |
| REQ-04 | edge | CAR 1 / 2 / 3 giờ | 20.000 / 20.000 / 30.000 | 2 giờ cuối gói, giờ thứ 3 thêm 10.000 | Equality |
| REQ-04 | edge | CAR 19 / 20 / 21 giờ | 190.000 / 200.000 / 200.000 | Phí chưa giới hạn 190.000 / 200.000 / 210.000 | Equality |
| REQ-05 | positive | (1, 3) / (3, 4) | ≈33,333333 / 75% | Tỉ số số xe/sức chứa theo phần trăm | Approx |
| REQ-05 | negative | (0, −1) / (0, 0) | `INVALID_CAPACITY` | Sức chứa không dương | Raises + match |
| REQ-05 | edge | (0, 3) / (3, 3) | 0% / 100% | Trống hoặc đầy | Equality |
| REQ-06 | positive | `can_enter(A)`, nợ 0, không blacklist | true | Biển hợp lệ, đủ cả ba điều kiện vào | Boolean |
| REQ-06 | negative | `can_enter` biển `59a-12345` / A trong blacklist | false / false | Sai mẫu hoặc bị chặn | Boolean |
| REQ-06 | negative | A vừa trùng xe, vừa ở blacklist, bãi đầy, yêu cầu TRUCK | `NOT_ALLOWED`, state giữ nguyên | Điều kiện vào được kiểm đầu tiên | Raises + match, equality |
| REQ-06 | edge | `can_enter(A)` với nợ 99.999 / 100.000 / 100.001 | true / false / false | “DƯỚI” loại cả trường hợp bằng ngưỡng | Equality |
| REQ-06 | edge | Check-in A CAR, nợ đúng 100.000, bãi trống | `NOT_ALLOWED`, state giữ nguyên | Check-in từ chối tại biên nợ | Raises + match, equality |
| REQ-07 | positive | Check-in A MOTORBIKE tại T, bãi trống | `occupied=1`, `inside={A: (MOTORBIKE, T)}`, state khác giữ nguyên | Ghi đúng xe/giờ vào và tăng đúng một xe | Equality |
| REQ-07 | negative | Check-in biển `59a-12345`, bãi trống | `NOT_ALLOWED`, state giữ nguyên | REQ-06 chặn thao tác, nhánh thành công của REQ-07 không xảy ra | Raises + match, equality |
| REQ-07 | edge | A đã vào, check-in B CAR tại T+1 phút vào chỗ cuối | `occupied=2`, giữ A, thêm `B: (CAR, T+1 phút)`, state khác giữ nguyên | REQ-07 tăng đúng một xe khi vẫn còn đúng một chỗ | Equality |
| REQ-08 | positive | Bãi 1 chỗ vừa trả A sau 30 phút. Check-in B tại T+30 phút | `occupied=1`, chỉ có B CAR, doanh thu vẫn 5.000 | Chỗ được trả lại nên REQ-08 không chặn, REQ-07 ghi B | Equality |
| REQ-08 | negative | Bãi 1/1 chứa A. Check-in B CAR | `LOT_FULL`, state giữ nguyên | Đủ điều kiện khác nhưng hết chỗ | Raises + match, equality |
| REQ-08 | edge | Bãi 1/1 chứa A. Check-in lại A MOTORBIKE | `LOT_FULL`, state giữ nguyên | Ở biên sức chứa lỗi đầy bãi ưu tiên hơn lỗi trùng | Raises + match, equality |
| REQ-09 | positive | A đã ra. Check-in lại A CAR tại T+30 phút | `occupied=1`, A mang loại và giờ mới, doanh thu vẫn 5.000 | A không còn ở trong bãi nên không bị chặn vì trùng biển | Equality |
| REQ-09 | negative | A đã vào bãi 1/2. Check-in A CAR tại T+1 phút | `ALREADY_INSIDE` | Đủ điều kiện và còn chỗ, trùng biển hiện có | Raises + match |
| REQ-09 | edge | A đã vào bãi 1/2. Check-in A CAR tại T+1 phút | `ALREADY_INSIDE`, `occupied=1` và state giữ nguyên | Còn đúng một chỗ nhưng yêu cầu trùng không được chiếm chỗ đó | Raises + match, equality |
| REQ-10 | positive | A MOTORBIKE và B CAR cùng trong bãi. A ra T+30 phút | Phí 5.000, còn B CAR, `occupied=1`, doanh thu 5.000 | Áp REQ-02/03 và chỉ xóa xe trả phí | Equality |
| REQ-10 | positive | B CAR đã trả 20.000. A MOTORBIKE ra T+30 phút | Phí 5.000, bãi trống, doanh thu 25.000 | 20.000 + 5.000, không ghi đè tổng cũ | Equality |
| REQ-10 | negative | A MOTORBIKE ở bãi. Giờ ra T−1 giây | `INVALID_TIME`, state giữ nguyên | REQ-02 cấm giờ ngược, giao dịch chưa hoàn tất | Raises + match, equality |
| REQ-10 | edge | A MOTORBIKE ra đúng T+4 giờ | Phí 5.000, bãi trống, doanh thu 5.000 | Giờ tròn không tăng thêm, đúng mép gói MOTORBIKE | Equality |
| REQ-11 | positive | A đang ở bãi và check-out đúng biển tại T+45 phút | Phí 5.000, bãi trống, doanh thu 5.000 | Có xe cần tìm nên không có `NOT_INSIDE`, theo REQ-10/03 | Equality |
| REQ-11 | negative | A check-out khi bãi trống / chỉ chứa B | `NOT_INSIDE`, state giữ nguyên trong từng trường hợp | Tra theo biển cần ra, không theo việc bãi có xe hay không | Raises + match, equality |
| REQ-11 | edge | A vừa trả phí sau 30 phút, yêu cầu ra lần thứ hai cùng thời điểm | `NOT_INSIDE`, state giữ nguyên, doanh thu 5.000 | Lượt thành công đã xóa A, không tính phí lần nữa | Raises + match, equality |
| REQ-12 | positive | A MOTORBIKE ra sau 30 phút, mất vé. B CAR đã trả 20.000 | Phí 55.000, bãi trống, doanh thu 75.000 | 5.000 + 50.000 vào cả phí và tổng cũ 20.000 | Equality |
| REQ-12 | positive | A CAR vào 00:00 và ra 21:15 cùng ngày, mất vé, doanh thu cũ 0 | Phí 250.000, bãi trống, doanh thu 250.000 | Phí giữ CAR chạm trần 200.000, phụ thu riêng 50.000 theo REQ-12 | Equality |
| REQ-12 | negative | A không ở trong bãi, check-out mất vé | `NOT_INSIDE`, state giữ nguyên | REQ-11 từ chối giao dịch, không ghi phụ thu riêng | Raises + match, equality |
| REQ-12 | edge | A MOTORBIKE vào và ra tại T, mất vé | Phí 55.000, bãi trống, doanh thu 55.000 | REQ-02 tính tối thiểu 1 giờ và REQ-12 cộng 50.000 | Equality |

## Câu hỏi cho BA/PO

| REQ | Cần xác nhận | Phạm vi dùng cho test hiện tại |
|---|---|---|
| REQ-01, 06, 11 | Có chuẩn hóa chữ thường/khoảng trắng ở điểm nhập? Có chấp nhận chữ số ngoài ASCII? Nếu chuẩn hóa, check-in và check-out dùng khóa chuẩn nào? | Kiểm biển dạng chuẩn và biển chữ thường ở API theo mẫu hiện tại. Hai phương án nhập chữ thường ở Phần 3.2. |
| REQ-02, 03, 04 | Thiết bị ghi giờ đến phút hay giữ cả giây/phần lẻ? Gọi trực tiếp `parking_fee` với số giờ lẻ có được hỗ trợ? | Kiểm làm tròn lên trên thời điểm được truyền, gồm ngay trên một giờ. Phí nhận số giờ nguyên trong bộ test. |
| REQ-03, 04, 12 | Mức trần nhiều ngày tính theo lượt hay ngày? Nếu theo ngày, ngày lịch hay khối 24 giờ, gói giá và làm tròn có đặt lại không? Phụ thu có luôn tách riêng khỏi trần mỗi ngày? | REQ-12 cộng 50.000 vào phí đã tính theo REQ-04, ca áp trần diễn ra trong cùng một ngày. Phần 3.6 ghi ca cho hai cách tính nhiều ngày. |
| REQ-05 | `occupied<0` hoặc `occupied>capacity` có bị từ chối không? | Chỉ dùng số xe trong miền 0 đến capacity. |
| REQ-07 | Check-in thành công có hợp đồng giá trị trả về không? | Kiểm đúng nội dung ghi nhận và số xe theo đề. |
