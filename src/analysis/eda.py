"""
eda.py - Khám phá dữ liệu theo giờ
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 1)
====================================================================================
Giúp hiểu cấu trúc chuỗi trước khi chọn lag và rolling window:
1. describe_series: thống kê mô tả, số quan sát, khoảng thời gian, tần suất.
2. hourly_profile, weekday_profile: mức tiêu thụ trung bình theo giờ trong ngày và theo thứ
   trong tuần, cho thấy chu kỳ ngày (24) và chu kỳ tuần (168).
3. Kết quả dùng để chọn LAG_LIST (1, 24, 168) và cửa sổ rolling, và để giải thích feature
   importance ở Bước 7.
"""
