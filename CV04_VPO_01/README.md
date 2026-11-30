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

## 3. Phương pháp dóng hàng

### 3.1. Cách xử lý và lý do lựa chọn

Bố cục trang đối diện cho phép ghép các bản theo đúng cặp trang. Từ ảnh scan và JSON OCR, quy trình gom các khối Hán, dịch âm và dịch nghĩa trên cùng trang, rồi ghép bản dịch thơ ở trang lẻ đối diện theo thứ tự câu. Tọa độ OCR hỗ trợ việc ghép khi dữ liệu có đủ hộp chữ.

Đầu ra gồm bảng song ngữ bốn cột (Hán, Dịch âm, Dịch nghĩa, Dịch thơ) ở định dạng TSV và Excel cùng hai tệp văn bản sạch Hán và Việt.

### 3.2. Kiểm chứng và xử lý trường hợp khó

Đối chiếu TSV với Excel, so từng dòng văn bản sạch với bảng dóng hàng và dùng cờ QA để chọn các dòng cần rà theo bản in. Nếu bản dịch thơ khác số dòng, các câu liền kề có thể bị ghép lệch. Dùng cặp ảnh đối diện để xác định lại ranh giới câu. Giữ ô trống khi bản in thiếu vế và dùng `[MASK]` cho chữ Hán không đọc được.

## 4. Cấu trúc thư mục

```text
CV04_VPO_01/
├── 01_nguon/
│   └── *.png
├── 02_ocr_tho/
│   ├── han/
│   ├── viet/
│   ├── ocr_results.jsonl
│   └── ocr_run_summary.json
├── 03_text_sach/
│   ├── han.txt
│   └── viet.txt
├── 04_dong_hang/
│   ├── VPO_01_parallel.tsv
│   ├── VPO_01_parallel.xlsx
│   ├── qa_report.json
│   └── word_coverage_report.json
└── README.md
```

Ảnh PNG được đặt theo số trang PDF. Hai thư mục `han/` và `viet/` trong `02_ocr_tho/` chứa JSON OCR theo trang.

## 5. Chạy lại từ OCR đã lưu

Chạy từ thư mục gốc của dự án sau khi cài các phụ thuộc trong `requirements.txt`. Dùng dữ liệu OCR đã lưu và thư mục `config/`. Xem [README gốc](../README.md) để biết cách chuẩn bị nguồn và chạy OCR từ ảnh.

```powershell
python -X utf8 main.py align --book VPO_01
python -X utf8 main.py validate
```
