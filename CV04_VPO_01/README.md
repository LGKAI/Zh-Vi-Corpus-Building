# VPO_01 Hán Văn Tinh Túy

## 1. Nguồn tài liệu và công cụ

Ấn bản của **Lãng Nhân (Phùng Tất Đắc)**. Tệp nguồn được cấp cho nhóm là `raw_data/Hán văn tinh tuý - Lãng Nhân.pdf`.

PDF scan 386 trang. Phạm vi xử lý là trang sách 1–375 (PDF 7–381). Ba bản Hán, dịch âm và dịch nghĩa thường in ở trang chẵn. Dịch thơ hoặc tiêu đề nằm ở trang lẻ đối diện. Cột dịch nghĩa để trống khi nguồn không có, như ở *Thạch Hào lại* và *Thu dạ hoài ngâm*.

**Khối lượng xử lý** gồm 375 trang OCR và 375 trang đầu vào dóng hàng. Nhóm dùng PyMuPDF để kết xuất PNG 300 DPI, OpenCV/Pillow để tiền xử lý và PaddleOCR phồn thể (`chinese_cht`) cùng VietOCR (`vgg_transformer`) cho OCR đã lưu. Python làm sạch, dóng hàng và xuất Excel OpenXML.

## 2. Thống kê và tự kiểm tra

| Chỉ số | Số lượng |
| --- | ---: |
| Cặp nội dung, không tính tiêu đề | **1.234** |
| Dòng tiêu đề bài | 25 |
| Tổng dòng trong TSV và dữ liệu Excel | 1.259 |
| Dòng Hán trong [han.txt](03_text_sach/han.txt), gồm tiêu đề | 1.259 |
| Dòng Việt trong [viet.txt](03_text_sach/viet.txt), gồm tiêu đề | 1.259 |
| Cặp nội dung có dịch nghĩa hoặc dịch thơ | 1.226 |
| Dòng nội dung có cờ QA tự động | 39/1.234 (3,16%) |

[TSV](04_dong_hang/VPO_01_parallel.tsv) và sheet `DONG_HANG` của [Excel](04_dong_hang/VPO_01_parallel.xlsx) khớp từng ô. Sheet `THONG_KE` ghi số liệu tổng hợp. Hai tệp văn bản sạch dùng UTF-8 NFC và khớp từng dòng với TSV. `viet.txt` lấy dịch nghĩa trước, sau đó đến dịch thơ và dịch âm. [Báo cáo QA](04_dong_hang/qa_report.json) ghi 0 dòng thiếu vế, 0 lỗi định dạng và 0 cờ sót ký hiệu chú thích. Cờ độ dài và lệch số đếm giúp chọn dòng đối soát. Tỷ lệ sai ngữ nghĩa cần được đánh giá trên mẫu đối chiếu với bản in.

## 3. Phương pháp theo mục 9 của hướng dẫn

1. **Lý do chọn.** Dóng theo bố cục trang đối diện để giữ đúng quan hệ giữa nguyên văn, phiên âm, dịch nghĩa và thơ dịch.
2. **Đầu vào và đầu ra.** Ảnh PDF và JSON OCR theo trang là đầu vào. Ghép các hàng Hán–âm–nghĩa theo khối cùng trang. Ghép thơ dịch với trang chẵn liền trước dựa trên thứ tự và tọa độ OCR khi có đủ tọa độ. Đầu ra là bảng bốn cột Hán, Dịch âm, Dịch nghĩa, Dịch thơ và hai tệp văn bản sạch.
3. **Cách kiểm chứng.** So từng ô của TSV với Excel, so văn bản sạch theo dòng và kiểm tra cờ trong báo cáo QA. Dùng ảnh scan để đối chiếu các trường hợp nghi lệch.
4. **Rủi ro và phương án dự phòng.** Nếu bản dịch thơ khác số dòng, quy trình có thể ghép nhầm các câu liền kề. Dùng cặp ảnh đối diện để xác định lại ranh giới và giữ ô trống khi bản in thiếu vế. Đánh dấu chữ Hán không đọc được bằng `[MASK]`.
5. **Khả năng tái lập.** Từ thư mục gốc, giữ OCR đã lưu trong `02_ocr_tho` và cấu hình trong `config`. Cài `requirements.txt` nếu cần, rồi chạy hai lệnh sau. Chạy lại OCR từ ảnh cần các mô hình OCR như mô tả ở [README gốc](../README.md).

```powershell
python -X utf8 main.py align --book VPO_01
python -X utf8 main.py validate
```
