# Lab 3 - Dự đoán chuỗi thời gian bằng Machine Learning (XGBoost)

Đây là **khung dự án chỉ gồm docstring**: mỗi file `.py` mô tả vai trò, yêu cầu theo đề và các hàm cần viết;
các notebook chỉ có tiêu đề và câu hỏi cần trả lời. Các thành viên tự triển khai code theo phân công.

## Cấu trúc
- `configs/settings.py`: tham số chung (N_LAGS, LAG_LIST, TEST_RATIO, N_SPLITS, HORIZON, XGB_PARAMS...)
- `src/`: logic (data, preprocessing, models, forecasting, analysis, evaluation, visualization)
- `notebooks/`: mỗi phần của đề một notebook, chỉ gọi hàm từ `src/` và viết nhận xét
- `tests/`: kiểm tra phần `src/`; `main.py`: điều phối pipeline
- `results/`: hình, bảng và mô hình xuất ra; `docs/bao_cao.md`: báo cáo

## Dữ liệu
Hourly Energy Consumption (PJM, đơn vị MW), file `AEP_hourly.csv`:
https://www.kaggle.com/datasets/robikscube/hourly-energy-consumption?select=AEP_hourly.csv
Kaggle yêu cầu đăng nhập nên tải thủ công và đặt vào `data/raw/AEP_hourly.csv`.
