# VPO_02 Thể loại từ Việt Nam thời trung đại

## Nguồn tài liệu và công cụ

Ấn bản của **Phạm Văn Ánh**. Tệp nguồn được cấp cho nhóm là `raw_data/Thể loại từ VN thời trung đại - Phạm Văn Ánh.pdf`.

PDF scan 645 trang. Xử lý phần tuyển dịch, trang sách 127–540 (PDF 134–547). Lớp văn bản không giữ đầy đủ chữ Hán. PDF 378–380 chứa bốn bài chỉ in phiên âm Nôm. PDF 545–547 là bảng tra từ điệu. Hai khoảng này có OCR nhưng được loại khỏi bước dóng hàng. Phần khuyết được ghi trong [thống kê nguồn](../docs/2_THONG_KE_BO_SUNG.md).

**Khối lượng xử lý** gồm 414 trang OCR và 408 trang đầu vào dóng hàng. Nhóm dùng PyMuPDF để kết xuất PNG 300 DPI, OpenCV/Pillow để tiền xử lý và PaddleOCR phồn thể (`chinese_cht`) cùng VietOCR (`vgg_transformer`) cho OCR đã lưu. Python làm sạch, dóng hàng và xuất Excel OpenXML.

## Thống kê và tự kiểm tra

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

## Quy trình dóng hàng

Quy trình cắt đầu trang, nhận diện đường kẻ chú thích và gom các khối văn bản theo từng bài xuyên trang. Với thơ, thứ tự dòng và âm đọc hỗ trợ việc ghép nguyên văn với bản dịch. Bản dịch theo nguyên điệu được lưu ở cột Dịch thơ. Những dòng nghi lẫn tiêu đề hoặc chú thích được rà theo ảnh gốc. Giữ ô trống khi bản in thiếu vế và dùng `[MASK]` cho chữ Hán không đọc được.

## Cấu trúc thư mục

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

## Chạy lại từ OCR đã lưu

Chạy từ thư mục gốc của dự án sau khi cài các phụ thuộc trong `requirements.txt`. Dùng dữ liệu OCR đã lưu và thư mục `config/`. Xem [README gốc](../README.md) để biết cách chuẩn bị nguồn và chạy OCR từ ảnh.

```powershell
python -X utf8 main.py align --book VPO_02
python -X utf8 main.py validate
```
