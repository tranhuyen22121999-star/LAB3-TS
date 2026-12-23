"""
test_metrics.py - Kiểm thử chỉ số đánh giá (src/evaluation/metrics.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 6)
====================================================================================
Các nhóm kiểm thử với số liệu tính tay:
1. MAE, RMSE, MAPE đúng giá trị trên ví dụ nhỏ; dự báo hoàn hảo cho sai số 0 và R² = 1.
2. R²: bằng 0 khi dự báo luôn bằng trung bình của y thực; âm khi tệ hơn trung bình.
3. RMSE >= MAE; RMSE nhạy với outlier hơn MAE.
4. MAPE không lỗi khi giá trị thực bằng 0; độ dài khác nhau phải báo lỗi.
5. compare_models trả về bảng đủ 4 chỉ số (MAE, RMSE, MAPE, R²); largest_error đúng thời điểm.
"""
