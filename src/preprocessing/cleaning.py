"""
cleaning.py - Làm sạch chuỗi theo giờ
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 1)
====================================================================================
Chuẩn bị dữ liệu để tạo lag features đúng thứ tự thời gian:
1. report_quality: báo cáo số timestamp trùng, số giờ bị thiếu, số giá trị NaN, khoảng thời gian.
2. drop_duplicate_timestamps: xử lý timestamp trùng (thường do đổi giờ mùa hè), ví dụ lấy trung bình.
3. to_hourly: đưa về lưới giờ đều đặn bằng asfreq("h") để lag k luôn tương ứng đúng k giờ trước.
4. fill_missing: lấp các giờ thiếu (interpolate theo thời gian, giới hạn số giờ liên tiếp được lấp).
5. clean_series: gộp các bước trên; mọi thao tác thực hiện trên bản sao, dữ liệu gốc giữ nguyên.
Lưu ý: nếu lưới giờ không đều thì lag_k không còn nghĩa "k giờ trước" và mô hình bị sai.
"""
