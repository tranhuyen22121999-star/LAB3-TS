"""
conftest.py - Fixture dùng chung cho bộ test
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - mọi bước)
====================================================================================
Các test không phụ thuộc file Kaggle hay Internet, nên dùng dữ liệu tự sinh có cấu trúc đã biết:
1. hourly_series: khoảng 60 ngày theo giờ, có chu kỳ ngày 24 + xu hướng nhẹ + nhiễu nhỏ,
   index DatetimeIndex tần suất giờ (giống AEP_hourly sau khi làm sạch).
2. ramp_series: chuỗi 0, 1, 2, ... theo giờ, dùng kiểm tra giá trị lag và rò rỉ dữ liệu bằng tay.
3. dirty_series: chuỗi có timestamp trùng và giờ bị thiếu để test làm sạch.
Tất cả dùng seed cố định để kết quả luôn tái lập.
"""
