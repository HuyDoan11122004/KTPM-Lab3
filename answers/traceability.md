# Truy vết từ test data đến kết quả và defect

Bảng chọn 26 ca đại diện đủ 12 REQ. Phạm vi gồm toàn bộ 9 ca FAIL trên v1, các ca đối chứng sát biên và những ca phát hiện mutant M01. Cột dòng dẫn tới dữ liệu đầu vào. Mỗi test ID dẫn tới hàm pytest tương ứng. Với ca parametrize, tìm test ID trong CSV để xem chính xác bộ tham số.

Nguồn trạng thái là [Execution v1](../reports/v1/test_execution.csv) và [Execution v2](../reports/v2/test_execution.csv). Dấu — trong cột Defect nghĩa là ca PASS trên v1 nên không quy lỗi cho ca đó.

| REQ | Test data | Expected cần quan sát | Test ID | v1 | v2 | Defect |
|---|---|---|---|---|---|---|
| REQ-01 | [Dòng 8](../test_data/test_data.md#L8) | Biển chữ thường → false | [TC-004](../test_functions.py#L23) | PASS | PASS | — |
| REQ-02 | [Dòng 12](../test_data/test_data.md#L12) | 59 phút 59 giây → 1 giờ | [TC-015](../test_functions.py#L57) | PASS | PASS | — |
| REQ-02 | [Dòng 12](../test_data/test_data.md#L12) | 60 phút → 1 giờ | [TC-016](../test_functions.py#L57) | FAIL | PASS | [DEF-01](../defects/defects.md#L5) |
| REQ-02 | [Dòng 12](../test_data/test_data.md#L12) | 60 phút + 1 µs → 2 giờ | [TC-017](../test_functions.py#L57) | PASS | PASS | — |
| REQ-02 | [Dòng 12](../test_data/test_data.md#L12) | 120 phút → 2 giờ | [TC-018](../test_functions.py#L57) | FAIL | PASS | [DEF-01](../defects/defects.md#L5) |
| REQ-03 | [Dòng 16](../test_data/test_data.md#L16) | MOTORBIKE 16 giờ → 29.000 đ | [TC-027](../test_functions.py#L81) | PASS | PASS | — |
| REQ-03 | [Dòng 16](../test_data/test_data.md#L16) | MOTORBIKE 17 giờ → 30.000 đ | [TC-028](../test_functions.py#L81) | PASS | PASS | — |
| REQ-03 | [Dòng 16](../test_data/test_data.md#L16) | MOTORBIKE 18 giờ → 30.000 đ | [TC-029](../test_functions.py#L81) | PASS | PASS | — |
| REQ-04 | [Dòng 21](../test_data/test_data.md#L21) | CAR 20 giờ → 200.000 đ | [TC-037](../test_functions.py#L104) | PASS | PASS | — |
| REQ-04 | [Dòng 21](../test_data/test_data.md#L21) | CAR 21 giờ → 200.000 đ | [TC-038](../test_functions.py#L104) | PASS | PASS | — |
| REQ-04 | [Dòng 19](../test_data/test_data.md#L19) | TRUCK check-in khi bãi đầy và trùng biển → `INVALID_VEHICLE`, giữ state | [TC-045](../test_parking.py#L40) | PASS | PASS | — |
| REQ-05 | [Dòng 22](../test_data/test_data.md#L22) | 1 xe / 3 chỗ → xấp xỉ 33,333333% | [TC-039](../test_functions.py#L114) | PASS | PASS | — |
| REQ-06 | [Dòng 28](../test_data/test_data.md#L28) | Nợ 99.999 đ → được vào | [TC-050](../test_parking.py#L84) | PASS | PASS | — |
| REQ-06 | [Dòng 28](../test_data/test_data.md#L28) | Nợ 100.000 đ → không được vào | [TC-051](../test_parking.py#L84) | FAIL | PASS | [DEF-02](../defects/defects.md#L27) |
| REQ-06 | [Dòng 28](../test_data/test_data.md#L28) | Nợ 100.001 đ → không được vào | [TC-052](../test_parking.py#L84) | PASS | PASS | — |
| REQ-06 | [Dòng 29](../test_data/test_data.md#L29) | Check-in với nợ 100.000 đ → `NOT_ALLOWED`, giữ state | [TC-053](../test_parking.py#L91) | FAIL | PASS | [DEF-02](../defects/defects.md#L27) |
| REQ-07 | [Dòng 32](../test_data/test_data.md#L32) | Check-in xe B ở chỗ cuối → 2 xe, giữ A và ghi nhận B | [TC-056](../test_parking.py#L120) | PASS | PASS | — |
| REQ-08 | [Dòng 35](../test_data/test_data.md#L35) | Bãi 1/1 và trùng biển → `LOT_FULL`, giữ state | [TC-059](../test_parking.py#L158) | PASS | PASS | — |
| REQ-09 | [Dòng 37](../test_data/test_data.md#L37) | Check-in trùng khi bãi còn chỗ → `ALREADY_INSIDE` | [TC-061](../test_parking.py#L182) | PASS | PASS | — |
| REQ-09 | [Dòng 38](../test_data/test_data.md#L38) | Check-in trùng khi bãi còn chỗ → `ALREADY_INSIDE`, giữ `occupied=1` và state | [TC-062](../test_parking.py#L188) | FAIL | PASS | [DEF-03](../defects/defects.md#L47) |
| REQ-10 | [Dòng 40](../test_data/test_data.md#L40) | B đã trả 20.000 đ, A trả 5.000 đ → doanh thu 25.000 đ | [TC-064](../test_parking.py#L215) | PASS | PASS | — |
| REQ-10 | [Dòng 42](../test_data/test_data.md#L42) | MOTORBIKE đúng 4 giờ → phí và doanh thu 5.000 đ | [TC-066](../test_parking.py#L234) | FAIL | PASS | [DEF-01](../defects/defects.md#L5) |
| REQ-11 | [Dòng 45](../test_data/test_data.md#L45) | Yêu cầu ra lần hai → `NOT_INSIDE`, doanh thu vẫn 5.000 đ | [TC-070](../test_parking.py#L266) | PASS | PASS | — |
| REQ-12 | [Dòng 46](../test_data/test_data.md#L46) | MOTORBIKE mất vé → phí 55.000 đ, doanh thu 75.000 đ | [TC-071](../test_parking.py#L279) | FAIL | PASS | [DEF-04](../defects/defects.md#L67) |
| REQ-12 | [Dòng 47](../test_data/test_data.md#L47) | CAR mất vé vượt trần → phí và doanh thu 250.000 đ | [TC-072](../test_parking.py#L290) | FAIL | PASS | [DEF-04](../defects/defects.md#L67) |
| REQ-12 | [Dòng 49](../test_data/test_data.md#L49) | MOTORBIKE mất vé, thời lượng 0 → phí và doanh thu 55.000 đ | [TC-074](../test_parking.py#L309) | FAIL | PASS | [DEF-04](../defects/defects.md#L67) |

## Hai cách đọc kết quả

- **Cùng đầu vào, khác assertion.** TC-061 chỉ kiểm ngoại lệ `ALREADY_INSIDE` nên v1 PASS. TC-062 kiểm thêm `occupied` và snapshot. v1 tăng `occupied` lên 2 rồi ném đúng ngoại lệ, khiến TC-062 FAIL tại phép so với 1. Sau khi dời lệnh tăng bộ đếm xuống sau kiểm tra trùng biển, cả hai ca PASS.
- **Cùng test, khác lỗi tùy phiên bản.** TC-072 trên v1 nhận đúng phí 250.000 đ rồi FAIL vì doanh thu chỉ ghi 200.000 đ (DEF-04). Trên M01, ca FAIL ngay tại phép so phí vì trả về 270.000 đ. Cả bốn ca bắt M01 đều được đối chiếu trong [thí nghiệm coverage và mutant](coverage_experiment.md).
