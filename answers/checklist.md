# Checklist STLab03 EduParking

Assignment quy định tiêu chí của EduParking. Instruction cung cấp quy trình thực hiện, cấu trúc test, công cụ báo cáo và cách xác nhận lỗi.

## Assignment 1.4 và 1.5

1. [x] 1.4 Bước 1. Ghi lại 12 luật, suy ra expected và ghi câu hỏi cho BA/PO.
2. [x] 1.4 Bước 2. Lập bảng positive, negative và edge, gồm biên gói giá, mức trần, thời gian và nợ.
3. [x] 1.4 Bước 3. Viết hai file unit test theo AAA, lớp `TestReqNN…` và tên hàm theo loại.
4. [x] 1.4 Bước 4. Dùng `test_report.py` từ Instruction 6.2 để xuất v1 nguyên bản.
5. [x] 1.4 Bước 5. Xác nhận từng FAIL bằng ba câu hỏi của Instruction 7.1, sau đó lập defect report.
6. [x] 1.4 Bước 6. Sao lưu v1, sửa ứng dụng, chạy lại toàn bộ test và so sánh báo cáo.
7. [x] 1.5 Bảng test data đủ 12 REQ, có input, expected, cách suy ra và assertion.
8. [x] 1.5 Unit test có ít nhất 36 case chạy, mỗi REQ ít nhất 2 case.
9. [x] 1.5 Có ít nhất 10 case cho mỗi loại positive, negative và edge.
10. [x] 1.5 Có equality, boolean, `pytest.approx` và `pytest.raises` có `match`.
11. [x] 1.5 REQ-08, 09, 10, 12 kiểm tra kết quả/ngoại lệ và trạng thái. REQ-09 có hai test riêng.
12. [x] 1.5 Có `setup_method`, `teardown_method` và ít nhất 5 hàm parametrize. Mỗi test có bãi riêng.
13. [x] 1.5 Coverage trên `parking_app.py` đạt line ≥ 95% và branch ≥ 90%.
14. [x] 1.5 Mỗi phiên bản có Excel, dashboard/biểu đồ, pytest HTML, CSV, JUnit XML, coverage JSON và log.
15. [x] 1.5 Mỗi FAIL được quy về defect có bằng chứng. Có ít nhất 3 defect.
16. [x] 1.5 Chạy ít nhất 4 mutant trên v2, lập bảng kết quả và nhận xét.
17. [—] 1.5 GitHub và README thuộc phạm vi bỏ qua theo yêu cầu.

## Assignment 2.2 và 2.3

18. [x] 2.2 Giải thích test biên REQ-03 ở 4, 5, 16, 17 giờ.
19. [x] 2.2 Giải thích vì sao REQ-09 tách test ngoại lệ và test `occupied`.
20. [x] 2.2 Đếm số lần `setup_method` chạy từ output.
21. [x] 2.2 Phân biệt FAIL, BLOCKED và tình huống BLOCKED.
22. [x] 2.2 Giải thích cách tính pass rate và `req_covered`.
23. [x] 2.3 Mỗi defect có ID, tựa đề, REQ/test ID/tên test và cách tái hiện.
24. [x] 2.3 Mỗi defect có expected/actual, state trước/sau và nguyên nhân đến hàm/dòng lệnh.
25. [x] 2.3 Mỗi defect có severity/priority kèm lý do, cách sửa và phạm vi regression.

## Assignment 3 và 4

26. [x] 3.1 Miễn phí 15 phút đầu.
27. [x] 3.2 Biển số viết thường và câu hỏi BA/PO.
28. [x] 3.3 Check-out giờ ra sai và state.
29. [x] 3.4 Test phụ thuộc thứ tự.
30. [x] 3.5 Đổi giá CAR và phạm vi regression.
31. [x] 3.6 Gửi qua đêm nhiều ngày và câu hỏi BA/PO.
32. [x] 3.7 Report PASS 100% với traceability 9/12.
33. [x] 3.8 Coverage 100% với mutant bỏ trần còn sống.
34. [x] 4 Câu 1. Test Pyramid.
35. [x] 4 Câu 2. Ice-cream Cone.
36. [x] 4 Câu 3. Unit, API và UI test.
37. [x] 4 Câu 4. AAA và một Act.
38. [x] 4 Câu 5. Tên test.
39. [x] 4 Câu 6. Điều xảy ra sau assertion FAIL.
40. [x] 4 Câu 7. So sánh float và lưu tiền.
41. [x] 4 Câu 8. `pytest.raises` với `match`.
42. [x] 4 Câu 9. `assert x is True` và `assert x`.
43. [x] 4 Câu 10. Setup, teardown và lỗi.
44. [x] 4 Câu 11. Test isolation.
45. [x] 4 Câu 12. Parametrize và vòng lặp.
46. [x] 4 Câu 13. Positive, negative và edge với `parking_fee`.
47. [x] 4 Câu 14. BVA và EP.
48. [x] 4 Câu 15. State khi giao dịch bị từ chối.
49. [x] 4 Câu 16. Line và branch coverage.
50. [x] 4 Câu 17. Giới hạn của coverage 100%.
51. [x] 4 Câu 18. Killed mutant và mutant tương đương.
52. [x] 4 Câu 19. Phân biệt FAIL do ứng dụng và do test.
53. [x] 4 Câu 20. FIRST và cách áp dụng.
54. [x] 4.1 A. Phân tích test luôn xanh và viết lại.
55. [x] 4.1 B. Phân tích hai lệnh trong `raises`, sửa biển số và viết lại.
56. [x] 4.1 C. Phân tích expected sao chép và viết lại.
57. [x] 4.1 D. Phân tích state dùng chung và viết lại.

## Assignment 6 và đối chiếu kết quả

58. [x] Traceability đủ 12/12, không có UNMAPPED.
59. [x] Tổng test và số theo loại đáp ứng ngưỡng.
60. [x] Mỗi test có assertion và độc lập.
61. [x] Có báo cáo v1 nguyên bản và v2, với hash test trùng khớp.
62. [x] Mỗi FAIL có defect, v2 xanh với expected giữ nguyên.
63. [x] Bảng mutant có kết quả chạy và nhận xét.
64. [x] Phần 3 đủ 5 ý mỗi tình huống, Phần 4 đủ 20 câu và 4 bài review.
65. [x] Notebook chạy từ thư mục làm việc sạch, giữ output, nén báo cáo. Bài làm dùng dữ liệu tổng hợp và không đưa thông tin cá nhân hoặc thông tin xác thực.

## Đã bỏ qua

GitHub, README, PDF Report, ảnh minh chứng E01–E12 và email nộp bài theo giới hạn phạm vi. Phần giải thích mục 2.2 và dữ liệu chạy vẫn nằm trong các tệp Markdown, notebook và báo cáo máy sinh.
