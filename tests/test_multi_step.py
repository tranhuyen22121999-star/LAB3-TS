"""
test_multi_step.py - Kiểm thử dự báo nhiều bước (src/forecasting/multi_step.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Nâng cao 2)
====================================================================================
Các nhóm kiểm thử:
1. recursive_forecast trả về đúng số bước, index nối tiếp sau đoạn dữ liệu quá khứ.
2. Dự báo đệ quy chỉ dùng quá khứ và chính các dự báo trước đó (đổi giá trị tương lai thực
   không làm đổi kết quả).
3. direct_forecast huấn luyện đúng số mô hình bằng số horizon và trả về đúng số bước.
4. error_by_horizon trả về bảng đủ các horizon, giá trị không âm.
"""
