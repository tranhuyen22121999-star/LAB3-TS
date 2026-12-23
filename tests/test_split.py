"""
test_split.py - Kiểm thử chia dữ liệu (src/preprocessing/split.py)
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 4 và Nâng cao 3)
====================================================================================
Các nhóm kiểm thử:
1. train_test_split_ts: đúng tỷ lệ, giữ thứ tự thời gian, không trùng lặp, ghép lại bằng bản gốc.
2. Tỷ lệ không hợp lệ phải báo lỗi.
3. make_cv_splits (TimeSeriesSplit): mỗi fold có chỉ số train nhỏ hơn chỉ số validation,
   train mở rộng dần qua các fold, không có phần giao nhau.
"""
