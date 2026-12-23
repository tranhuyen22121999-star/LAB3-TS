"""
metrics.py - Chỉ số đánh giá dự báo
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 6)
====================================================================================
Đánh giá chất lượng dự báo bằng MAE, RMSE, MAPE và R²:
1. MAE: sai số tuyệt đối trung bình, cùng đơn vị MW, dễ diễn giải.
2. RMSE: căn bậc hai sai số bình phương trung bình, phạt nặng sai số lớn (nhạy với outlier).
3. MAPE: sai số phần trăm trung bình (%); chỉ dùng được khi giá trị thực khác 0.
4. R²: tỷ lệ phương sai được mô hình giải thích. R² = 1 là hoàn hảo, 0 là bằng mức dự đoán
   trung bình, âm nghĩa là tệ hơn dự đoán trung bình. Tính trên tập test.
5. evaluate: trả về dict đủ 4 chỉ số; compare_models: bảng so sánh nhiều mô hình
   (XGBoost, Linear Regression, Random Forest, baseline); largest_error: thời điểm sai lệch lớn nhất.
"""
