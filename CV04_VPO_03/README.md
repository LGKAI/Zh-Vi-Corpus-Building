# VPO_03 Thơ văn Lý–Trần, Tập II, Quyển Thượng

## 1. Nguồn tài liệu và công cụ

Ấn bản của **Nguyễn Huệ Chi chủ biên**. Tệp nguồn được cấp cho nhóm là `raw_data/Thơ văn Lý-Trần tập 2 - Nguyễn Huệ Chi.pdf`.

PDF scan 965 trang. Phạm vi bao ngoài là trang sách 19–863 (PDF 17–861). Bỏ PDF 25 (trang trắng), 493–525 và 688–703 khi chọn trang OCR. Bước dóng hàng bỏ tiếp PDF 323–324, 526–535 và 704–714. Bản dịch nghĩa [Thiền tông chỉ nam tự](01_nguon/bai_03_thien_tong_chi_nam_tu_dich_nghia.txt) do chị Lưu Như cung cấp để bù phần dịch bị thiếu ở PDF 25.

**Khối lượng xử lý** gồm 795 trang OCR và 772 trang đầu vào dóng hàng. Nhóm dùng PyMuPDF để kết xuất PNG 300 DPI, OpenCV/Pillow để tiền xử lý và PaddleOCR phồn thể (`chinese_cht`) cùng VietOCR (`vgg_transformer`) cho OCR đã lưu. Python làm sạch, dóng hàng và xuất Excel OpenXML.

## 2. Thống kê và tự kiểm tra

| Chỉ số | Số lượng |
| --- | ---: |
| Cặp nội dung, không tính tiêu đề | **4.781** |
| Dòng tiêu đề bài | 284 |
| Tổng dòng trong TSV và dữ liệu Excel | 5.065 |
| Dòng Hán trong [han.txt](03_text_sach/han.txt), gồm tiêu đề | 5.065 |
| Dòng Việt trong [viet.txt](03_text_sach/viet.txt), gồm tiêu đề | 5.065 |
| Cặp nội dung có dịch nghĩa hoặc dịch thơ | 4.766 |
| Dòng nội dung có cờ QA tự động | 329/4.781 (6,88%) |

[TSV](04_dong_hang/VPO_03_parallel.tsv) và sheet `DONG_HANG` của [Excel](04_dong_hang/VPO_03_parallel.xlsx) khớp từng ô. Sheet `THONG_KE` ghi số liệu tổng hợp. Hai tệp văn bản sạch dùng UTF-8 NFC và khớp từng dòng với TSV. `viet.txt` lấy dịch nghĩa trước, sau đó đến dịch thơ và dịch âm. [Báo cáo QA](04_dong_hang/qa_report.json) ghi 0 dòng thiếu vế, 0 lỗi định dạng và 0 cờ sót ký hiệu chú thích. Cờ độ dài và lệch số đếm giúp chọn dòng đối soát. Tỷ lệ sai ngữ nghĩa cần được đánh giá trên mẫu đối chiếu với bản in.

## 3. Phương pháp theo mục 9 của hướng dẫn

1. **Lý do chọn.** Kết hợp dóng theo bố cục hai cột, phân đoạn tác phẩm xuyên trang và hiệu đính theo scan vì cuốn này có cả thơ, phú và văn xuôi.
2. **Đầu vào và đầu ra.** Ảnh PDF và JSON OCR theo trang là đầu vào. Dóng thơ theo thứ tự và ngữ âm. Dóng văn xuôi theo từng tác phẩm bằng quy hoạch động có xét độ dài, neo từ và số đếm. Áp dụng các bản hiệu đính theo số bài in và khoảng trang PDF. Đầu ra là bảng bốn cột Hán, Dịch âm, Dịch nghĩa, Dịch thơ và hai tệp văn bản sạch.
3. **Cách kiểm chứng.** So từng ô của TSV với Excel, so văn bản sạch theo dòng và kiểm tra cờ trong báo cáo QA. Dùng ảnh scan để đối chiếu các trường hợp nghi lệch.
4. **Rủi ro và phương án dự phòng.** OCR có thể bỏ sót thơ ở bố cục hai cột hoặc trộn ghi chú với câu dịch. Nhóm hiệu đính 104 dòng của 11 bài từ ảnh nguồn, tăng ròng 54 dòng nội dung. Đối chiếu thêm những dòng OCR còn nghi vấn bằng ảnh và dữ liệu tọa độ. Đánh dấu chữ Hán không đọc được bằng `[MASK]`.
5. **Khả năng tái lập.** Từ thư mục gốc, giữ OCR đã lưu trong `02_ocr_tho` và cấu hình trong `config`. Cài `requirements.txt` nếu cần, rồi chạy hai lệnh sau. Chạy lại OCR từ ảnh cần các mô hình OCR như mô tả ở [README gốc](../README.md).

Các bản hiệu đính theo bài được lưu trong [cấu hình VPO_03](../config/vpo03_reviewed_works.json). Cần giữ cả tệp hiệu đính và bản dịch nghĩa bổ sung khi tái lập.

```powershell
python -X utf8 main.py align --book VPO_03
python -X utf8 main.py validate
```
