"""
test_models.py - Kiểm thử mô hình (xgboost_model, baselines, tuning)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 5 và Nâng cao 3, 4)
====================================================================================
Các nhóm kiểm thử trên dữ liệu giả lập (dữ liệu nhỏ để chạy nhanh):
1. XGBoost: fit rồi predict ra đúng số dòng, cùng index với X_test; cùng seed cho cùng kết quả.
2. Lưu và nạp mô hình cho dự đoán giống nhau.
3. Linear Regression, Random Forest dùng chung giao diện fit/predict; baseline seasonal_naive
   cho giá trị đúng bằng giá trị cách đây một chu kỳ.
4. Trên chuỗi có chu kỳ rõ, XGBoost có RMSE nhỏ hơn dự đoán hằng số bằng trung bình.
5. tune_xgb trả về tham số nằm trong PARAM_GRID và bảng kết quả đủ số tổ hợp.
"""
