# Mutation testing trên EduParking v2

Mỗi mutant thay đúng một đoạn trong bản v2 rồi chạy toàn bộ 74 ca trong thư mục tạm. Trước khi kết luận, lấy FAIL từ JUnit và kiểm số ca, mã thoát, lỗi setup/thu thập và skip. V2 chuẩn có 74 PASS. Notebook chứa phép thay, tiến trình và output thực tế.

| Mutant | Thay đổi | REQ bị kiểm | PASS | FAIL | Kết quả | Ví dụ tên ca đỏ |
|---|---|---|---:|---:|---|---|
| M01 | Bỏ áp trần giá | REQ-03/04/12 | 70 | 4 | killed | `test_edge_motorbike_package_and_cap[17-30000]` |
| M02 | Cho nợ đúng 100.000 bằng `<=` | REQ-06 | 72 | 2 | killed | `test_edge_can_enter_requires_debt_strictly_below_limit[100000-False]` |
| M03 | Bỏ khoản cộng 50.000 khi mất vé | REQ-12 | 71 | 3 | killed | `test_positive_lost_ticket_adds_surcharge_to_fee_and_prior_revenue` |
| M04 | Đổi đơn giá mỗi giờ thêm MOTORBIKE từ 2.000 lên 3.000 | REQ-03 | 71 | 3 | killed | `test_positive_motorbike_fee_inside_and_beyond_package[6-9000]` |
| M05 | Bỏ làm tròn lên khi còn phần lẻ của giờ | REQ-02 | 72 | 2 | killed | `test_positive_partial_hour_rounds_up[90-2]` |
| M06 | Tăng số xe trước khi kiểm biển trùng | REQ-09 | 73 | 1 | killed | `test_edge_duplicate_keeps_occupied_and_state_with_one_space_left` |

**Kết quả 6/6 killed.** M01 cho thấy các điểm trên trần ở cả hai biểu giá có tác dụng. M02 và M05 được phân biệt nhờ nợ đúng ngưỡng và thời lượng có phần lẻ. M06 vẫn giữ đúng thông điệp ngoại lệ nhưng bị bắt bởi phép kiểm số xe. Kết quả áp dụng cho sáu đột biến đã chạy.
