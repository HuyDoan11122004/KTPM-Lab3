# Defect report EduParking v1

Báo cáo [Execution v1](../reports/v1/test_execution.csv) ghi 9 FAIL. Mỗi node ID dưới đây được chạy trong một tiến trình pytest riêng trên cùng bản v1. Cả 9 lệnh trả exit code 1 và mỗi output kết thúc bằng `1 failed`. Notebook giữ output xác nhận này. Các bảng state lấy từ lượt tái hiện trực tiếp trên v1. A là `59A-12345`, B là `51B-54321`, T là 08:00 ngày 01/03/2026. Trong các bảng, `(n, inside, R)` lần lượt là số xe, dữ liệu xe trong bãi và doanh thu (đồng).

## DEF-01 — Giờ tròn bị tính thêm một giờ

| Trace | Tên test | Expected theo yêu cầu và dữ liệu Arrange | Chạy riêng |
|---|---|---|---|
| REQ-02 · TC-016 | `test_edge_around_whole_hours[exactly-1h]` | REQ-02 nêu đúng 60 phút tính 1 giờ. T → T+60 phút là hai mốc hợp lệ. | 1 FAIL |
| REQ-02 · TC-018 | `test_edge_around_whole_hours[exactly-2h]` | Làm tròn lên của đúng 2 giờ vẫn là 2. T → T+120 phút là hai mốc hợp lệ. | 1 FAIL |
| REQ-10 · TC-066 | `test_edge_exit_after_exactly_four_hours_stays_in_motorbike_package` | REQ-02 cho 4 giờ tròn và REQ-03 định giá gói 4 giờ là 5.000. Arrange có một A MOTORBIKE hợp lệ trong bãi. REQ-10 cộng khoản phí đó vào doanh thu. | 1 FAIL |

**Tái hiện.** Gọi `parked_hours(T, T + timedelta(hours=1))` và lặp lại với 2 giờ. Tạo `ParkingLot(2)`, check-in A MOTORBIKE tại T rồi check-out tại T+4 giờ với vé còn.

| Test ID | State trước | Expected | Actual v1 |
|---|---|---|---|
| TC-016 | Hàm thuần, hai timestamp | 1 giờ | 2 giờ |
| TC-018 | Hàm thuần, hai timestamp | 2 giờ | 3 giờ |
| TC-066 | (1, A → MOTORBIKE tại T, 0) | Phí 5.000, sau (0, {}, 5.000) | Phí 7.000, sau (0, {}, 7.000) |

**Root cause.** [`parked_hours`, dòng 19–20](../parking_app_v1.py#L19) bỏ phần giây rồi thực hiện `minutes // 60 + 1`. Phần `+1` áp dụng cho cả bội số dương của 60. Khoản chênh lệch đi tiếp vào `check_out` tại dòng 70.

**Severity / Priority.** Major / P1. Có thể thu dư khi thời lượng đúng mép gói và đưa số tiền sai vào doanh thu.

**Fix & Regression.** Chia `timedelta` cho một giờ để lấy thương và phần dư. Chỉ làm tròn lên khi còn dư và giữ tối thiểu một giờ. Chạy lại TC-016/018/066, các biên sát giờ của REQ-02, kiểm phí và toàn suite.

## DEF-02 — Cho xe nợ đúng 100.000 đ vào bãi

| Trace | Tên test | Expected theo yêu cầu và dữ liệu Arrange | Chạy riêng |
|---|---|---|---|
| REQ-06 · TC-051 | `test_edge_can_enter_requires_debt_strictly_below_limit[100000-False]` | “DƯỚI 100.000đ” loại cả giá trị bằng ngưỡng. A hợp lệ và không trong blacklist, nợ 100.000. | 1 FAIL |
| REQ-06 · TC-053 | `test_edge_check_in_rejects_debt_at_limit_without_changing_state` | Check-in của A phải báo `NOT_ALLOWED`. Xe CAR hợp lệ, bãi trống và không bị lỗi khác che khuất. | 1 FAIL |

**Tái hiện.** Đặt `lot.debts[A] = 100_000` trên bãi 2 chỗ mới. Gọi `can_enter(A)`. Trên cùng trạng thái ban đầu, gọi `check_in(A, "CAR", T)`.

| Test ID | State trước | Expected | Actual v1 |
|---|---|---|---|
| TC-051 | (0, {}, 0), nợ A 100.000 | `False`, giữ nguyên state | `True`, giữ nguyên state |
| TC-053 | (0, {}, 0), nợ A 100.000 | `ValueError(NOT_ALLOWED)`, giữ nguyên state | Trả `None`, sau (1, A → CAR tại T, 0), nợ vẫn 100.000 |

**Root cause.** [`can_enter`, dòng 52](../parking_app_v1.py#L52) dùng `<= DEBT_LIMIT`, bao gồm nợ đúng 100.000. `check_in` dựa vào kết quả này để kiểm điều kiện đầu tiên.

**Severity / Priority.** Major / P1. Chính sách công nợ bị vượt ngay tại giá trị biên thường gặp và lượt gửi bị ghi nhận trái điều kiện.

**Fix & Regression.** Đổi điều kiện thành `< DEBT_LIMIT`. Chạy lại TC-051/053, nhóm 99.999/100.000/100.001, các ca ưu tiên `NOT_ALLOWED` và toàn suite.

## DEF-03 — Check-in trùng làm tăng số xe dù bị từ chối

| Trace | Tên test | Expected theo yêu cầu và dữ liệu Arrange | Chạy riêng |
|---|---|---|---|
| REQ-09 · TC-062 | `test_edge_duplicate_keeps_occupied_and_state_with_one_space_left` | REQ-09 đòi `ALREADY_INSIDE` và giữ số xe. Arrange có A trong bãi 1/2, khác giờ/loại ở lần thử lại để phát hiện nếu bản ghi A bị ghi đè. | 1 FAIL |

**Tái hiện.** Tạo bãi 2 chỗ, đưa A MOTORBIKE vào tại T. Gọi `check_in(A, "CAR", T + timedelta(minutes=1))`. Ghi lỗi và đọc `occupied`, `inside` và `revenue`.

| State trước | Expected | Actual v1 |
|---|---|---|
| (1, A → MOTORBIKE tại T, 0) | `ValueError(ALREADY_INSIDE)`, sau vẫn (1, A → MOTORBIKE tại T, 0) | Đúng `ValueError(ALREADY_INSIDE)`, sau (2, A → MOTORBIKE tại T, 0). Nợ, blacklist và sức chứa giữ nguyên. |

TC-061 kiểm riêng ngoại lệ nên PASS trên v1. TC-062 quan sát thêm bộ đếm nên phát hiện lỗi.

**Root cause.** [`check_in`, dòng 61–63](../parking_app_v1.py#L61) tăng `occupied` trước khi xác minh biển số chưa tồn tại trong `inside`.

**Severity / Priority.** Critical / P1. Số xe ảo có thể báo đầy và chặn xe mới dù còn chỗ vật lý thực tế.

**Fix & Regression.** Chuyển tăng bộ đếm sau điều kiện trùng, giữ thứ tự điều kiện vào → hợp lệ loại xe → sức chứa → trùng biển. Chạy lại TC-061/062, nhóm REQ-07/08 và toàn suite.

## DEF-04 — Phụ thu mất vé bị thiếu trong doanh thu

| Trace | Tên test | Expected theo yêu cầu và dữ liệu Arrange | Chạy riêng |
|---|---|---|---|
| REQ-12 · TC-071 | `test_positive_lost_ticket_adds_surcharge_to_fee_and_prior_revenue` | REQ-12 cộng 50.000 vào phí và doanh thu. B CAR đã trả 20.000, chỉ còn A MOTORBIKE có phí gửi 5.000 theo REQ-03. | 1 FAIL |
| REQ-12 · TC-072 | `test_positive_lost_ticket_surcharge_is_added_to_capped_car_fee` | REQ-04 giới hạn phí gửi CAR 200.000 và REQ-12 cộng riêng 50.000. Chỉ có A CAR từ 00:00 đến 21:15 cùng ngày, doanh thu cũ 0. | 1 FAIL |
| REQ-12 · TC-074 | `test_edge_lost_ticket_at_zero_duration_charges_minimum_and_surcharge` | REQ-02 tính tối thiểu 1 giờ, REQ-03 cho phí gửi 5.000. Chỉ có A MOTORBIKE với hai timestamp bằng nhau và mất vé. | 1 FAIL |

**Tái hiện.** Với TC-071, tạo doanh thu cũ bằng một lượt CAR của B trong 30 phút. Check-in A MOTORBIKE rồi gọi `check_out(A, T+30 phút, lost_ticket=True)`. Với TC-072/074, dùng bãi 2 chỗ riêng, check-in A CAR lúc 00:00 cho TC-072 và A MOTORBIKE lúc T cho TC-074. Gọi check-out tại 21:15 và T tương ứng, bật mất vé.

| Test ID | State trước | Expected | Actual v1 |
|---|---|---|---|
| TC-071 | (1, A → MOTORBIKE tại T, 20.000) | Phí 55.000, sau (0, {}, 75.000) | Phí 55.000, sau (0, {}, 25.000) |
| TC-072 | (1, A → CAR tại 00:00, 0) | Phí 250.000, sau (0, {}, 250.000) | Phí 250.000, sau (0, {}, 200.000) |
| TC-074 | (1, A → MOTORBIKE tại T, 0) | Phí 55.000, sau (0, {}, 55.000) | Phí 55.000, sau (0, {}, 5.000) |

**Root cause.** [`check_out`, dòng 71–73](../parking_app_v1.py#L71) ghi `self.revenue += fee` trước khi bổ sung `LOST_TICKET` vào `fee`. Phí trả về có phụ thu còn sổ doanh thu hụt đúng 50.000 đ/lượt.

**Severity / Priority.** Critical / P1. Doanh thu bị thiếu so với tiền thực thu và sai lệch cộng dồn qua các lượt mất vé.

**Fix & Regression.** Chuyển ghi doanh thu xuống sau khi tính phụ thu. Chạy lại TC-071/072/074, ca REQ-10 cộng dồn không mất vé, ca REQ-12 xe vắng và toàn suite.
