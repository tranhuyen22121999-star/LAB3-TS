"""
multi_step.py - Dự báo nhiều bước (multi-step)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Nâng cao 2)
====================================================================================
Dự báo h bước tiếp theo thay vì chỉ 1 bước:
1. recursive_forecast: dự báo 1 bước, đưa kết quả dự báo vào làm lag cho bước kế tiếp.
   Đơn giản, dùng một mô hình, nhưng sai số tích lũy theo số bước.
2. direct_forecast: huấn luyện một mô hình riêng cho mỗi horizon h (mục tiêu y_(t+h)).
   Không tích lũy sai số kiểu đệ quy nhưng cần nhiều mô hình.
3. error_by_horizon: sai số (MAE, RMSE) theo từng bước dự báo; thường tăng khi h tăng.
4. Hai cách phải dùng đúng cùng bộ đặc trưng với features.py và không dùng giá trị thực của tương lai.
"""
