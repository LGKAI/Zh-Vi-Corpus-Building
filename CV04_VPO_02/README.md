# VPO_02 Thể loại từ Việt Nam thời trung đại

## 1. Kiểm kê nguồn

- **Ấn bản và tệp nguồn.** *Thể loại từ Việt Nam thời trung đại* (kiểm kê ghi Phạm Văn Ánh / Nguyễn Xuân Diện – Nguyễn Quảng Tuân), PDF scan 645 trang do môn học cấp, lưu tại `raw_data/Thể loại từ VN thời trung đại - Phạm Văn Ánh.pdf`. Lớp chữ của PDF bị lỗi chữ Hán nên nhóm nhận dạng từ ảnh.
- **Ánh xạ và phạm vi.** Số trang PDF = số trang sách + 7 đối với trang sách 1–593. OCR **414 trang** của Phần Ba, phần tuyển tập và tuyển dịch, tương ứng trang sách 127–540 (PDF 134–547). Dóng hàng **408 trang** sau khi bỏ PDF 378–380 (bốn bài thiếu nguyên văn) và PDF 545–547 (bảng tra từ điệu).
- **Ngoài phạm vi OCR.** PDF 1–7 là bìa và mục lục đầu sách. PDF 8–133 là hai phần chuyên khảo tiếng Việt. PDF 548–645 là phụ lục và tài liệu tham khảo. Phụ lục 3 có ảnh tư liệu chữ Hán ở PDF 552–604, được kiểm kê theo các mục dưới đây.

### 1.1. Bài từ khuyết nguyên văn

Bốn bài từ Nôm của **Phạm Thái**, trích *Sơ kính tân trang* (`A.1390` / `AB.275`), chỉ in phiên âm Quốc ngữ. Các bài này đã được OCR nhưng nằm ngoài bảng dóng hàng vì thiếu chữ gốc và bản dịch nghĩa.

| Điệu từ và câu mở đầu | Trang sách / PDF |
| --- | --- |
| *Tây giang nguyệt* — “Oanh yến véo von gọi khách…” | 371 / 378 |
| *Tây giang nguyệt* — “Im ỉm màn sương đợi khách…” | 372 / 379 |
| *Nhất tiễn mai* — “Tuyết sương lác đác nguyệt mờ mờ…” | 372 / 379 |
| *Nhất tiễn mai* — “Trăng soi vằng vặc vóc non mờ…” | 372–373 / 379–380 |

Ba bài khuyết một phần chữ Hán vẫn được dóng ở phần còn đủ căn cứ.

| Tác giả và bài | Trang sách / PDF | Phần khuyết |
| --- | --- | --- |
| Lý Đạo Tái (Huyền Quang), *Tây giang nguyệt* (“Bạch thước thị hà ứng triệu…”) | 131–133 / 138–140 | Khuyết hạ phiến, bốn câu sau được đánh dấu `[...]` trong nguồn |
| Nguyễn Huy Oánh, bài 4 *Toại sơ hành trạng* (*Quế chi hương*) | 214–218 / 221–225 | Khuyết một chữ ở câu cuối, ghi `霸橋[MASK]詩` |
| Phạm Nguyễn Du, bài 5 *Mậu Tuất niên tự kinh hồi Nghệ…* (*Hành hương tử*) | 296–297 / 303–304 | Khuyết hạ phiến (tám câu sau) do mất tờ 30 |

### 1.2. Kiểm kê ảnh chữ Hán ở Phụ lục 3

| Quyển, tác giả và nguồn | Trang sách / PDF | Đã dịch ở Phần Ba | Phần chỉ có chữ Hán |
| --- | --- | --- | --- |
| *Thạc Đình di cảo*, Nguyễn Huy Oánh (`A.3135`) | 547–556 / 554–563 | 9/9 bài từ | 0 bài từ |
| *Hoa Thiều ngâm lục*, Phan Huy Chú (`A.2041`) | 557–566 / 564–573 | 1 bài Tựa và 8/8 bài từ | 9 bài thơ thất ngôn đi kèm |
| *Lưu Hương kí*, Hồ Xuân Hương (`HN.336`) | 567–571 / 574–578 | 4/4 bài từ | *Thu tứ ca* và lời ghi |
| *Cổ Duệ từ*, Nguyễn Phúc Miên Thẩm (*Từ học quý san*, 1936) | 572–596 / 579–604 | 6/114 bài từ và bài Bạt | 108 bài từ thuộc 98 đề mục |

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

[TSV](04_dong_hang/VPO_02_parallel.tsv) và [Excel](04_dong_hang/VPO_02_parallel.xlsx) khớp từng ô. Hai tệp sạch khớp từng dòng với TSV. `viet.txt` ưu tiên dịch nghĩa, rồi dịch thơ, rồi dịch âm theo từng dòng. [Báo cáo QA](04_dong_hang/qa_report.json) ghi **0 dòng thiếu vế, 0 lỗi định dạng và 0 cờ sót ký hiệu chú thích**. Tính cả tiêu đề, có 97/2.170 (4,47%) dòng được gắn cờ tự động.

## 3. Phương pháp dóng hàng

### 3.1. Công cụ, mô hình và dữ liệu

**Đầu vào và công cụ.** PyMuPDF kết xuất PDF thành ảnh PNG 300 DPI. OpenCV/Pillow xử lý ảnh và vùng đọc trước khi nhận dạng. PaddleOCR với cấu hình `chinese_cht` đọc chữ Hán phồn thể. VietOCR với mô hình `vgg_transformer` đọc phiên âm Quốc ngữ và các bản dịch tiếng Việt. Hai mô hình được chọn theo hệ chữ của từng vùng. JSON OCR theo trang lưu văn bản và tọa độ hộp chữ để phục vụ dóng và rà soát.

**Đầu ra.** Mã Python làm sạch và dóng từ JSON OCR đã lưu. Bảng kết quả có bốn cột theo thứ tự Hán, Dịch âm, Dịch nghĩa và Dịch thơ, với dòng tiêu đề đặt trước từng bài. TSV dùng UTF-8, không có hàng tên cột. Excel OpenXML có hai sheet `DONG_HANG` và `THONG_KE`. Văn bản sạch gồm hai tệp UTF-8 NFC, mỗi tệp một ngôn ngữ và cùng thứ tự với TSV.

### 3.2. Cách dóng và lý do lựa chọn

Các bản của một bài từ thường nằm ở các khối nối tiếp qua nhiều trang. Nhóm xác định ranh giới từng bài và từng khối trước khi ghép để tránh lẫn nội dung giữa các bài.

1. Bỏ vùng đầu trang và dò đường kẻ chú thích để giới hạn vùng đọc OCR. Từ JSON OCR, nhận diện tiêu đề và các khối nguyên văn, phiên âm, dịch nghĩa, dịch theo nguyên điệu. Gom các khối xuyên trang theo bài, tách các bài nhỏ trong chùm khi nhận diện được tiêu đề.
2. Dóng Hán với phiên âm dựa vào thứ tự câu, từ điển âm Hán–Việt và số chữ so với số âm tiết. Khi OCR bỏ sót dòng hoặc ghép theo thứ tự cho kết quả yếu, dùng quy hoạch động theo tín hiệu âm đọc và độ dài để tìm cặp phù hợp. Ghép dịch nghĩa theo dòng khi tương ứng, hoặc theo các đoạn đã tách khi số dòng lệch. Đưa bản dịch theo nguyên điệu vào cột Dịch thơ.

### 3.3. Kiểm chứng, rủi ro và phương án dự phòng

Chạy kiểm tra bốn cột, so từng ô giữa TSV và Excel, rồi so từng dòng của hai tệp sạch với TSV. Báo cáo QA đánh dấu các dấu hiệu như lệch độ dài hoặc số đếm. Các cờ dùng để chọn dòng đối chiếu, còn đánh giá sai nghĩa cần đọc cả hai vế trên mẫu đối chiếu với bản in.

OCR có thể trộn tiêu đề, chú thích hoặc hai bài cùng điệu. Rà theo ranh giới bài và ảnh gốc, nhất là ở nơi chuyển trang. Với các bài tàn khuyết, dóng phần còn đủ căn cứ và giữ dấu khuyết của nguồn. Giữ ô trống khi bản in thiếu bản tương ứng. Dùng `[MASK]` cho chữ Hán không đọc được.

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

Ảnh PNG được đặt tên theo số trang PDF. GitHub lưu 7 ảnh mẫu của cuốn này. Hai thư mục `han/` và `viet/` trong `02_ocr_tho/` chứa JSON nhận dạng theo trang.

## 5. Tái lập kết quả

Chạy từ thư mục gốc của repo. Giữ JSON OCR trong `02_ocr_tho/` và phạm vi trang trong [cấu hình sách](../config/book_manifest.json). Các lệnh dưới đây tái tạo văn bản sạch và bảng dóng hàng từ OCR đã lưu, sau đó kiểm định cả ba bộ. Bước này chạy được trên CPU và ghi lại các tệp đầu ra của VPO_02.

```powershell
python -m pip install -r requirements.txt
python -X utf8 main.py align --book VPO_02
python -X utf8 main.py validate
```

Để chạy lại OCR, đặt đúng PDF nguồn trong `raw_data/` và cài PaddlePaddle, PaddleOCR, VietOCR cùng OpenCV tương thích với môi trường. Trích ảnh theo danh sách trang của bốn thành viên trong `config/member_splits.json` để giữ đủ phạm vi OCR, kể cả các trang bị bỏ ở bước dóng hàng. Chạy trên bản sao để giữ bộ JSON gốc dùng đối chiếu. Phiên bản thư viện và trọng số OCR có thể ảnh hưởng kết quả nhận dạng.

```powershell
foreach ($member in 'hieu', 'khanh', 'khoa', 'kin') {
    python -X utf8 main.py extract --book VPO_02 --member $member --dpi 300
}
python -X utf8 main.py ocr --book VPO_02
```

Sau đó chạy lại `align` và `validate` ở trên.
