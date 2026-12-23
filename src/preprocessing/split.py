"""
split.py - Chia train/test theo thời gian và TimeSeriesSplit
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 4 và Nâng cao 3)
====================================================================================
Chia dữ liệu đúng cách cho chuỗi thời gian:
1. train_test_split_ts: phần đầu làm train, phần cuối làm test (ví dụ 80/20), KHÔNG shuffle.
   Vì sao: quan sát phụ thuộc theo thời gian; xáo trộn khiến mô hình nhìn thấy tương lai.
2. make_cv_splits: bọc TimeSeriesSplit(n_splits) để tune hyperparameter; mỗi fold dùng
   quá khứ để huấn luyện và đoạn liền sau để kiểm định (Nâng cao 3).
3. Tập test chỉ dùng để đánh giá cuối cùng, không dùng để chọn tham số.
"""
