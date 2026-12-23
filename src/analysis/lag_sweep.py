"""
lag_sweep.py - Khảo sát ảnh hưởng của số lag p
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Câu hỏi 2)
====================================================================================
Trả lời "Điều gì xảy ra khi tăng số lag p?":
1. sweep_lags: với mỗi p trong LAG_LIST, tạo đặc trưng, chia train/test, huấn luyện XGBoost,
   ghi MAE, RMSE, MAPE, R² trên test và thời gian huấn luyện.
2. Kỳ vọng: p quá nhỏ thiếu thông tin (bỏ lỡ chu kỳ 24, 168); p tăng thì sai số giảm đến một
   ngưỡng rồi bão hòa hoặc tăng do nhiễu và quá khớp, số đặc trưng và thời gian huấn luyện tăng.
3. Trả về bảng theo p để vẽ biểu đồ và viết nhận xét trong báo cáo.
"""
