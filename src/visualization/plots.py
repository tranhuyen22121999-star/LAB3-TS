"""
plots.py - Các hàm vẽ biểu đồ
Chuẩn hóa theo yêu cầu đề bài (Bài tập thực hành 3 - Dự đoán chuỗi thời gian sử dụng Machine Learning models - Bước 1, 6, 7 và Nâng cao)
====================================================================================
Gom các hàm vẽ dùng chung cho notebook và báo cáo (mỗi hàm trả về Figure):
1. plot_series, plot_profiles: chuỗi theo thời gian; mức tiêu thụ theo giờ và theo thứ trong tuần.
2. plot_actual_vs_forecast: giá trị thực và dự báo trên tập test (nên phóng to một đoạn ngắn
   như 1 tuần để nhìn rõ), kèm plot_residuals cho sai số theo thời gian.
3. plot_feature_importance: biểu đồ cột các đặc trưng quan trọng nhất (Bước 7).
4. plot_model_comparison: so sánh chỉ số giữa các mô hình (Nâng cao 4, Câu hỏi 1).
5. plot_lag_sweep, plot_horizon_error: sai số theo số lag p và theo horizon (Câu hỏi 2, Nâng cao 2).
6. save_fig: lưu hình vào results/figures/ để chèn vào báo cáo.
"""
