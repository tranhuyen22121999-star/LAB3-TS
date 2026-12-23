"""
loader.py - Tải dữ liệu tiêu thụ năng lượng theo giờ
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 1)
====================================================================================
Đề bài yêu cầu "Chuẩn bị dữ liệu" cho chuỗi đơn biến y_t (Hourly Energy Consumption, đơn vị MW):
1. load_series: đọc AEP_hourly.csv (cột Datetime và AEP_MW), chuyển Datetime sang kiểu
   datetime, đặt làm index, sắp xếp theo thời gian, trả về pandas Series.
2. Không sửa file gốc trong data/raw/; việc xử lý trùng/thiếu timestamp nằm ở cleaning.py.
3. Dữ liệu tải thủ công từ Kaggle (robikscube/hourly-energy-consumption) vào data/raw/ vì Kaggle
   yêu cầu đăng nhập; nếu thiếu file, báo lỗi rõ ràng chỉ dẫn đường dẫn cần đặt.
"""
