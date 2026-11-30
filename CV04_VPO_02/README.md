# VPO_02 Thể loại từ Việt Nam thời trung đại

## 1. Nguồn tài liệu và công cụ

Ấn bản của **Phạm Văn Ánh**. Tệp nguồn được cấp cho nhóm là `raw_data/Thể loại từ VN thời trung đại - Phạm Văn Ánh.pdf`.

PDF scan 645 trang. Xử lý phần tuyển dịch, trang sách 127–540 (PDF 134–547). Lớp văn bản không giữ đầy đủ chữ Hán. PDF 378–380 chứa bốn bài chỉ in phiên âm Nôm. PDF 545–547 là bảng tra từ điệu. Hai khoảng này có OCR nhưng được loại khỏi bước dóng hàng. Phần khuyết được ghi trong [thống kê nguồn](../docs/2_THONG_KE_BO_SUNG.md).

**Khối lượng xử lý** gồm 414 trang OCR và 408 trang đầu vào dóng hàng. Nhóm dùng PyMuPDF để kết xuất PNG 300 DPI, OpenCV/Pillow để tiền xử lý và PaddleOCR phồn thể (`chinese_cht`) cùng VietOCR (`vgg_transformer`) cho OCR đã lưu. Python làm sạch, dóng hàng và xuất Excel OpenXML.

## 2. Thống kê và tự kiểm tra

| Chỉ số | Số lượng |
| --- | ---: |
| Cặp nội dung, không tính tiêu đề | **1.995** |
| Dòng tiêu đề bài | 175 |
| Tổng dòng trong TSV và dữ liệu Excel | 2.170 |
| Dòng Hán trong [han.txt](03_text_sach/han.txt), gồm tiêu đề | 2.170 |
| Dòng Việt trong [viet.txt](03_text_sach/viet.txt), gồm tiêu đề | 2.170 |
| Cặp nội dung có dịch nghĩa hoặc dịch thơ | 1.995 |
| Dòng nội dung có cờ QA tự động | 66/1.995 (3,31%) |

[TSV](04_dong_hang/VPO_02_parallel.tsv) và sheet `DONG_HANG` của [Excel](04_dong_hang/VPO_02_parallel.xlsx) khớp từng ô. Sheet `THONG_KE` ghi số liệu tổng hợp. Hai tệp văn bản sạch dùng UTF-8 NFC và khớp từng dòng với TSV. `viet.txt` lấy dịch nghĩa trước, sau đó đến dịch thơ và dịch âm. [Báo cáo QA](04_dong_hang/qa_report.json) ghi 0 dòng thiếu vế, 0 lỗi định dạng và 0 cờ sót ký hiệu chú thích. Cờ độ dài và lệch số đếm giúp chọn dòng đối soát. Tỷ lệ sai ngữ nghĩa cần được đánh giá trên mẫu đối chiếu với bản in.

## 3. Phương pháp dóng hàng

### 3.1. Cách xử lý và lý do lựa chọn

Nguyên văn và các bản dịch của một bài thường trải qua nhiều trang. Từ ảnh scan và JSON OCR, quy trình cắt vùng đầu trang, nhận diện đường kẻ chú thích và gom các khối văn bản theo từng bài xuyên trang. Với thơ, thứ tự dòng và âm đọc hỗ trợ việc ghép nguyên văn với bản dịch. Bản dịch theo nguyên điệu được lưu ở cột Dịch thơ.

Đầu ra gồm bảng song ngữ bốn cột (Hán, Dịch âm, Dịch nghĩa, Dịch thơ) ở định dạng TSV và Excel cùng hai tệp văn bản sạch Hán và Việt.

### 3.2. Kiểm chứng và xử lý trường hợp khó

Đối chiếu TSV với Excel, so từng dòng văn bản sạch với bảng dóng hàng và dùng cờ QA để chọn các dòng cần rà theo bản in. Tiêu đề hoặc chú thích có thể lẫn vào nội dung khi OCR nhận sai ranh giới. Dùng ảnh gốc và các khối văn bản của từng bài để xác định lại ranh giới. Giữ ô trống khi bản in thiếu vế và dùng `[MASK]` cho chữ Hán không đọc được.

## 4. Cấu trúc thư mục

```text
CV04_VPO_02/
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
│   ├── VPO_02_parallel.tsv
│   ├── VPO_02_parallel.xlsx
│   ├── qa_report.json
│   └── word_coverage_report.json
└── README.md
```

Ảnh PNG được đặt theo số trang PDF. Hai thư mục `han/` và `viet/` trong `02_ocr_tho/` chứa JSON OCR theo trang.

## 5. Chạy lại từ OCR đã lưu

Chạy từ thư mục gốc của dự án sau khi cài các phụ thuộc trong `requirements.txt`. Dùng dữ liệu OCR đã lưu và thư mục `config/`. Xem [README gốc](../README.md) để biết cách chuẩn bị nguồn và chạy OCR từ ảnh.

```powershell
python -X utf8 main.py align --book VPO_02
python -X utf8 main.py validate
```
