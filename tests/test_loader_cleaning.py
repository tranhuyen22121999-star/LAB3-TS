"""
test_loader_cleaning.py - Kiểm thử tải và làm sạch dữ liệu
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 1)
====================================================================================
Các nhóm kiểm thử (src/data/loader.py và src/preprocessing/cleaning.py):
1. load_series: index là DatetimeIndex, đã sắp xếp theo thời gian, đọc đúng số dòng và giá trị.
2. Xử lý timestamp trùng: kết quả không còn index trùng.
3. to_hourly: lưới giờ đều đặn (asfreq "h"), giờ thiếu trở thành NaN rồi được lấp sau fill_missing.
4. clean_series không làm thay đổi chuỗi đầu vào và không còn NaN.
"""
