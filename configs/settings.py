"""
settings.py - Cấu hình chung cho toàn bộ Lab 3
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - mọi bước)
====================================================================================
Gom hằng số vào một nơi để notebook, src/ và main.py dùng chung, không "hard-code":
1. Đường dẫn: DATA_RAW (AEP_hourly.csv, giữ nguyên không sửa), DATA_PROCESSED (chuỗi đã làm sạch,
   bảng X và y), FIG_DIR, TABLE_DIR, MODEL_DIR (mô hình đã huấn luyện).
2. Tham số đặc trưng (Bước 2 và Nâng cao 1):
   - N_LAGS: số lag p mặc định (ví dụ 24 cho dữ liệu theo giờ).
   - LAG_LIST: các giá trị p để thử trong lag_sweep (câu hỏi 2), nên gồm 1, 24 và 168.
   - ROLLING_WINDOWS: cửa sổ rolling mean/std (ví dụ 24 và 168).
3. Tham số chia dữ liệu và đánh giá: TEST_RATIO (ví dụ 0.2), N_SPLITS cho TimeSeriesSplit,
   HORIZON cho dự báo multi-step.
4. Tham số mô hình: SEED, XGB_PARAMS (n_estimators, learning_rate, max_depth, subsample...),
   PARAM_GRID cho bước tune hyperparameter (Nâng cao 3).
"""
