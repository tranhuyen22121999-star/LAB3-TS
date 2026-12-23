"""
baselines.py - Các mô hình so sánh (Linear Regression, Random Forest, baseline ngây thơ)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Nâng cao 4 và Câu hỏi 1)
====================================================================================
Phục vụ so sánh với XGBoost trên cùng bảng đặc trưng và cùng tập train/test:
1. fit_linear_regression: mô hình tuyến tính (câu hỏi 1: so sánh XGBoost với Linear Regression).
2. fit_random_forest: Random Forest Regressor (Nâng cao 4).
3. seasonal_naive: dự báo bằng giá trị cách đây một chu kỳ (ví dụ 24 giờ) làm mốc tham chiếu;
   mô hình ML phải vượt được mốc này thì mới thật sự có giá trị.
4. Mọi mô hình dùng chung giao diện fit(X, y) và predict(X) để compare_models xử lý đồng nhất.
"""
