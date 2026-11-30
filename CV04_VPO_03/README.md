# VPO_03 Thơ văn Lý–Trần, Tập II, Quyển Thượng

## Nguồn tài liệu và công cụ

Ấn bản của **Nguyễn Huệ Chi chủ biên**. Tệp nguồn được cấp cho nhóm là `raw_data/Thơ văn Lý-Trần tập 2 - Nguyễn Huệ Chi.pdf`.

PDF scan 965 trang. Phạm vi bao ngoài là trang sách 19–863 (PDF 17–861). Bỏ PDF 25 (trang trắng), 493–525 và 688–703 khi chọn trang OCR. Bước dóng hàng bỏ tiếp PDF 323–324, 526–535 và 704–714. Bản dịch nghĩa [Thiền tông chỉ nam tự](01_nguon/bai_03_thien_tong_chi_nam_tu_dich_nghia.txt) do chị Lưu Như cung cấp để bù phần dịch bị thiếu ở PDF 25.

**Khối lượng xử lý** gồm 795 trang OCR và 772 trang đầu vào dóng hàng. Nhóm dùng PyMuPDF để kết xuất PNG 300 DPI, OpenCV/Pillow để tiền xử lý và PaddleOCR phồn thể (`chinese_cht`) cùng VietOCR (`vgg_transformer`) cho OCR đã lưu. Python làm sạch, dóng hàng và xuất Excel OpenXML.

## Thống kê và tự kiểm tra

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

## Quy trình dóng hàng

Quy trình phân đoạn từng tác phẩm và xử lý riêng từng kiểu bố cục. Thơ được ghép theo thứ tự dòng và tín hiệu âm đọc. Với văn xuôi, quy hoạch động cân nhắc độ dài, điểm neo từ vựng và số đếm. Nhóm hiệu đính 104 dòng của 11 bài theo bản in, tăng ròng 54 dòng nội dung. Các [bản hiệu đính theo số bài in và trang PDF](../config/vpo03_reviewed_works.json) được áp dụng lại khi chạy pipeline. Giữ ô trống khi bản in thiếu vế và dùng `[MASK]` cho chữ Hán không đọc được.

## Cấu trúc thư mục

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

## Chạy lại từ OCR đã lưu

Chạy từ thư mục gốc của dự án sau khi cài các phụ thuộc trong `requirements.txt`. Dùng dữ liệu OCR đã lưu và thư mục `config/`. Giữ cả bản dịch nghĩa bổ sung và bản hiệu đính đã lưu. Xem [README gốc](../README.md) để biết cách chuẩn bị nguồn và chạy OCR từ ảnh.

```powershell
python -X utf8 main.py align --book VPO_03
python -X utf8 main.py validate
```
