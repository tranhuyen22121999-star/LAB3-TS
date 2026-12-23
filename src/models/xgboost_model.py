"""
xgboost_model.py - Huấn luyện và dự đoán bằng XGBoost Regressor
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 5 và Bước 6)
====================================================================================
Đề bài yêu cầu huấn luyện XGBoost Regressor trên tập train:
1. build_xgb: tạo XGBRegressor từ XGB_PARAMS (có seed để tái lập).
2. fit_xgb: huấn luyện trên (X_train, y_train); có thể dành phần cuối của train làm tập
   kiểm định để early stopping (vẫn giữ thứ tự thời gian).
3. predict_xgb: dự đoán trên X_test, trả về Series cùng index với tập test.
4. save_model, load_model: lưu và nạp mô hình trong results/models/.
"""
