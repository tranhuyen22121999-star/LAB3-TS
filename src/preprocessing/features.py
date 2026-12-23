"""
features.py - Tạo lag features và bảng X, y (học có giám sát)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 2, Bước 3 và Nâng cao 1)
====================================================================================
Chuyển bài toán chuỗi thời gian thành học có giám sát: dùng p giá trị quá khứ để dự đoán y_t:
1. make_lag_features: tạo các cột lag_1, lag_2, ..., lag_p (lag_k tại thời điểm t bằng y_(t-k)).
2. add_rolling_features (Nâng cao 1): rolling mean và rolling std theo từng cửa sổ.
   BẮT BUỘC shift(1) trước khi tính để đặc trưng tại t chỉ dùng dữ liệu đến t-1,
   tránh rò rỉ dữ liệu (data leakage).
3. build_supervised: ghép đặc trưng, loại các dòng NaN ở đầu, trả về (X, y) với y là giá trị
   tại t và X chỉ gồm thông tin trước t; X và y cùng index (Bước 3: Chia X - y).
4. Quy tắc: không dùng giá trị tương lai; số dòng mất đi bằng số lag lớn nhất (hoặc cửa sổ lớn nhất).
"""
