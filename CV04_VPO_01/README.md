# VPO_01 Hán Văn Tinh Túy

## 1. Kiểm kê nguồn

- **Ấn bản và tệp nguồn.** *Hán Văn Tinh Túy* của Lãng Nhân (Phùng Tất Đắc), PDF scan 386 trang do môn học cấp, lưu tại `raw_data/Hán văn tinh tuý - Lãng Nhân.pdf`.
- **Ánh xạ và phạm vi.** Số trang PDF = số trang sách + 6. Xử lý trang sách 1–375 (PDF 7–381), đủ **375 trang OCR và 375 trang đầu vào dóng hàng**. Trong đó có 187 trang PDF chẵn mang phần chữ Hán (PDF 8–380). Trang lẻ đối diện chứa tiêu đề hoặc dịch thơ.
- **Loại trừ và khuyết bản dịch.** PDF 1–6 là bìa và lời nói đầu. PDF 382–386 (trang sách 376–380) là mục lục cuối sách. Các bài thiếu bản dịch nghĩa vẫn được giữ với ô Dịch nghĩa trống, chẳng hạn *Thạch Hào lại* (PDF 100) và *Thu dạ hoài ngâm* (PDF 367–381).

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

[TSV](04_dong_hang/VPO_01_parallel.tsv) và [Excel](04_dong_hang/VPO_01_parallel.xlsx) khớp từng ô. Hai tệp sạch khớp từng dòng với TSV. `viet.txt` ưu tiên dịch nghĩa, rồi dịch thơ, rồi dịch âm theo từng dòng. [Báo cáo QA](04_dong_hang/qa_report.json) ghi **0 dòng thiếu vế, 0 lỗi định dạng và 0 cờ sót ký hiệu chú thích**. Tính cả tiêu đề, có 40/1.259 (3,18%) dòng được gắn cờ tự động.

## 3. Phương pháp dóng hàng

### 3.1. Công cụ, mô hình và dữ liệu

**Đầu vào và công cụ.** PyMuPDF kết xuất PDF thành ảnh PNG 300 DPI. OpenCV/Pillow xử lý ảnh và vùng đọc trước khi nhận dạng. PaddleOCR với cấu hình `chinese_cht` đọc chữ Hán phồn thể. VietOCR với mô hình `vgg_transformer` đọc phiên âm Quốc ngữ và các bản dịch tiếng Việt. Hai mô hình được chọn theo hệ chữ của từng vùng. JSON OCR theo trang lưu văn bản và tọa độ hộp chữ để phục vụ dóng và rà soát.

**Đầu ra.** Mã Python làm sạch và dóng từ JSON OCR đã lưu. Bảng kết quả có bốn cột theo thứ tự Hán, Dịch âm, Dịch nghĩa và Dịch thơ, với dòng tiêu đề đặt trước từng bài. TSV dùng UTF-8, không có hàng tên cột. Excel OpenXML có hai sheet `DONG_HANG` và `THONG_KE`. Văn bản sạch gồm hai tệp UTF-8 NFC, mỗi tệp một ngôn ngữ và cùng thứ tự với TSV.

### 3.2. Cách dóng và lý do lựa chọn

Trang chẵn đã đặt các khối Hán, dịch âm và dịch nghĩa cạnh nhau. Trang lẻ tiếp theo thường mang bản dịch thơ của cùng bài. Vì vậy, nhóm dóng theo cặp trang để giữ đúng phạm vi của từng bản dịch.

1. Đọc các bộ ba Hán–âm–nghĩa từ bố cục OCR của trang chẵn. Nếu JSON thiếu bộ ba, ghép các danh sách theo thứ tự dòng. Dùng từ điển âm Hán–Việt và tập chữ dễ nhầm hình dạng để hỗ trợ sửa chữ khi số chữ Hán bằng số âm tiết. Chiếu dấu câu từ bản phiên âm lên vế Hán khi có căn cứ.
2. Ghép thơ dịch của trang lẻ kế tiếp theo thứ tự nếu hai vế có cùng số dòng. Khi lệch số dòng, dùng quy hoạch động xét thứ tự, độ dài, điểm neo từ vựng và tọa độ dọc khi đủ dữ liệu. Có thể gom nhiều dòng dịch thơ vào cùng ô bằng ` / ` hoặc để trống hàng chưa có bản dịch.

### 3.3. Kiểm chứng, rủi ro và phương án dự phòng

Chạy kiểm tra bốn cột, so từng ô giữa TSV và Excel, rồi so từng dòng của hai tệp sạch với TSV. Báo cáo QA đánh dấu các dấu hiệu như lệch độ dài hoặc số đếm. Các cờ dùng để chọn dòng đối chiếu, còn đánh giá sai nghĩa cần đọc cả hai vế trên mẫu đối chiếu với bản in.

Khi thơ dịch khác số dòng hoặc thiếu tọa độ OCR, kiểm tra cả hai trang đối diện trước khi tách hoặc gộp lại dòng. Với lỗi chữ gần hình dạng, dùng âm đọc để khoanh vùng rồi đọc lại bản in. Giữ ô trống khi bản in thiếu bản tương ứng. Dùng `[MASK]` cho chữ Hán không đọc được.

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

Ảnh PNG được đặt tên theo số trang PDF. GitHub lưu 13 ảnh mẫu của cuốn này. Hai thư mục `han/` và `viet/` trong `02_ocr_tho/` chứa JSON nhận dạng theo trang.

## 5. Tái lập kết quả

Chạy từ thư mục gốc của repo. Giữ JSON OCR trong `02_ocr_tho/` và phạm vi trang trong [cấu hình sách](../config/book_manifest.json). Các lệnh dưới đây tái tạo văn bản sạch và bảng dóng hàng từ OCR đã lưu, sau đó kiểm định cả ba bộ. Bước này chạy được trên CPU và ghi lại các tệp đầu ra của VPO_01.

```powershell
python -m pip install -r requirements.txt
python -X utf8 main.py align --book VPO_01
python -X utf8 main.py validate
```

Để chạy lại OCR, đặt đúng PDF nguồn trong `raw_data/` và cài PaddlePaddle, PaddleOCR, VietOCR cùng OpenCV tương thích với môi trường. Lệnh trích ảnh dùng phạm vi hợp lệ của cuốn này. Chạy trên bản sao để giữ bộ JSON gốc dùng đối chiếu. Phiên bản thư viện và trọng số OCR có thể ảnh hưởng kết quả nhận dạng.

```powershell
python -X utf8 main.py extract --book VPO_01 --pages valid --dpi 300
python -X utf8 main.py ocr --book VPO_01
```

Sau đó chạy lại `align` và `validate` ở trên.
