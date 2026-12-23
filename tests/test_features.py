"""
test_features.py - Kiểm thử tạo đặc trưng (src/preprocessing/features.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 2, 3 và Nâng cao 1)
====================================================================================
Các nhóm kiểm thử, đặc biệt quan trọng để chặn rò rỉ dữ liệu:
1. Số dòng: len(X) = len(y) = n trừ số lag lớn nhất; X và y cùng index; không còn NaN.
2. Giá trị lag đúng: lag_k tại thời điểm t bằng y_(t-k) (kiểm tra bằng ramp_series).
3. Không rò rỉ: thay đổi y_t không làm đổi bất kỳ đặc trưng nào tại t (kể cả rolling nhờ shift(1)).
4. Rolling mean/std: đúng công thức trên cửa sổ quá khứ, có đủ các cột mong đợi.
5. Hàm không làm thay đổi chuỗi đầu vào.
"""
