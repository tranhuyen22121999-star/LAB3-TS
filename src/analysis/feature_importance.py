"""
feature_importance.py - Phân tích feature importance
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 7)
====================================================================================
Tìm hiểu lag nào ảnh hưởng mạnh nhất đến dự báo:
1. get_importance: lấy độ quan trọng đặc trưng từ XGBoost (gain, weight hoặc cover).
2. top_features: k đặc trưng quan trọng nhất, sắp xếp giảm dần.
3. permutation_importance_ts (tùy chọn): đo mức giảm hiệu năng khi xáo trộn từng đặc trưng
   trên tập test, đáng tin hơn importance mặc định khi các lag tương quan mạnh.
4. Diễn giải: lag_1, lag_24, lag_168 nổi bật cho thấy tính liên tục ngắn hạn và chu kỳ ngày, tuần.
"""
