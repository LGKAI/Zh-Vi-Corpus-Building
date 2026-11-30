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

## 3. Phương pháp dóng hàng

### 3.1. Cách xử lý và lý do lựa chọn

Cuốn sách có thơ, phú và văn xuôi với nhiều kiểu bố cục. Từ ảnh scan, JSON OCR và bản dịch nghĩa bổ sung, quy trình phân đoạn từng tác phẩm, có xét bố cục hai cột. Dóng thơ dựa trên thứ tự dòng và tín hiệu âm đọc. Với văn xuôi, quy hoạch động cân nhắc độ dài, điểm neo từ vựng và số đếm.

Đầu ra gồm bảng song ngữ bốn cột (Hán, Dịch âm, Dịch nghĩa, Dịch thơ) ở định dạng TSV và Excel cùng hai tệp văn bản sạch Hán và Việt.

### 3.2. Kiểm chứng và xử lý trường hợp khó

Đối chiếu TSV với Excel, so từng dòng văn bản sạch với bảng dóng hàng và dùng cờ QA để chọn các dòng cần rà theo bản in. OCR có thể bỏ sót dòng ở bố cục hai cột hoặc lẫn chú thích vào câu dịch. Nhóm dùng ảnh nguồn và tọa độ OCR để rà soát, đã hiệu đính 104 dòng của 11 bài và tăng ròng 54 dòng nội dung. Các [bản hiệu đính theo số bài in và trang PDF](../config/vpo03_reviewed_works.json) được áp dụng lại khi chạy quy trình. Giữ ô trống khi bản in thiếu vế và dùng `[MASK]` cho chữ Hán không đọc được.

## 4. Cấu trúc thư mục

```text
CV04_VPO_03/
├── 01_nguon/
│   ├── *.png
│   └── bai_03_thien_tong_chi_nam_tu_dich_nghia.txt
├── 02_ocr_tho/
│   ├── han/
│   ├── viet/
│   ├── ocr_results.jsonl
│   └── ocr_run_summary.json
├── 03_text_sach/
│   ├── han.txt
│   └── viet.txt
├── 04_dong_hang/
│   ├── VPO_03_parallel.tsv
│   ├── VPO_03_parallel.xlsx
│   ├── qa_report.json
│   └── word_coverage_report.json
└── README.md
```

Ảnh PNG được đặt theo số trang PDF. Hai thư mục `han/` và `viet/` trong `02_ocr_tho/` chứa JSON OCR theo trang.

## 5. Chạy lại từ OCR đã lưu

Chạy từ thư mục gốc của dự án sau khi cài các phụ thuộc trong `requirements.txt`. Dùng dữ liệu OCR đã lưu và thư mục `config/`. Giữ cả bản dịch nghĩa bổ sung và bản hiệu đính đã lưu. Xem [README gốc](../README.md) để biết cách chuẩn bị nguồn và chạy OCR từ ảnh.

```powershell
python -X utf8 main.py align --book VPO_03
python -X utf8 main.py validate
```
