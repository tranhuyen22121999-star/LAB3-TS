"""
tuning.py - Tune hyperparameter bằng TimeSeriesSplit
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Nâng cao 3)
====================================================================================
Tìm tham số tốt cho XGBoost mà không làm rò rỉ thông tin tương lai:
1. tune_xgb: tìm kiếm trên PARAM_GRID (GridSearchCV hoặc RandomizedSearchCV) với cv là
   TimeSeriesSplit; chỉ dùng tập train.
2. Chỉ số chọn mô hình: RMSE (hoặc MAE) trung bình qua các fold.
3. Trả về tham số tốt nhất và bảng kết quả từng tổ hợp (cv_results) để đưa vào báo cáo.
4. Sau khi chọn tham số, huấn luyện lại trên toàn bộ train và đánh giá một lần trên test.
"""
