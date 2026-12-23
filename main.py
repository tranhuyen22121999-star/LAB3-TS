"""
main.py - Entry point điều phối toàn bộ pipeline Lab 3
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - toàn bộ đề)
====================================================================================
Quy trình thực thi gồm 4 giai đoạn, ứng với 7 bước của đề và phần nâng cao:

GIAI ĐOẠN 1: DATA PREPARATION (CHUẨN BỊ DỮ LIỆU) - Bước 1
  - Bước 1.1: Khởi tạo thư mục kết quả, nạp AEP_hourly.csv.
  - Bước 1.2: Làm sạch: timestamp trùng, giờ thiếu, đưa về lưới giờ đều đặn.
  - Bước 1.3: EDA: thống kê mô tả, chu kỳ theo giờ và theo tuần, vẽ chuỗi.

GIAI ĐOẠN 2: SUPERVISED DATASET (TẠO LAG FEATURES & CHIA DỮ LIỆU) - Bước 2, 3, 4
  - Bước 2.1: Tạo lag features (lag_1 đến lag_p).
  - Bước 2.2: Ghép X và y, bỏ các dòng NaN (Chia X - y).
  - Bước 2.3: Chia train/test theo thời gian (không shuffle).

GIAI ĐOẠN 3: TRAINING & EVALUATION (HUẤN LUYỆN & ĐÁNH GIÁ) - Bước 5, 6, 7
  - Bước 3.1: Huấn luyện XGBoost Regressor trên train, lưu mô hình.
  - Bước 3.2: Dự đoán trên test; đánh giá MAE, RMSE, MAPE, R²; vẽ thực tế và dự báo.
  - Bước 3.3: Feature importance: lag nào ảnh hưởng mạnh nhất.

GIAI ĐOẠN 4: ADVANCED & COMPARISON (BÀI TẬP NÂNG CAO & CÂU HỎI)
  - Bước 4.1: Thêm rolling mean/std và so sánh trước/sau.
  - Bước 4.2: Dự báo multi-step (recursive, direct), sai số theo horizon.
  - Bước 4.3: Tune hyperparameter bằng TimeSeriesSplit.
  - Bước 4.4: So sánh XGBoost với Linear Regression, Random Forest và baseline; khảo sát số lag p.
  - Bước 4.5: Lưu toàn bộ hình vào results/figures/ và bảng vào results/tables/ cho báo cáo.
"""
