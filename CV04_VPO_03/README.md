# VPO_03 Thơ văn Lý–Trần, Tập II, Quyển Thượng

## 1. Kiểm kê nguồn

- **Ấn bản và tệp nguồn.** *Thơ văn Lý–Trần*, Tập II, Quyển Thượng, do Nguyễn Huệ Chi chủ biên. PDF scan 965 trang do môn học cấp, lưu tại `raw_data/Thơ văn Lý-Trần tập 2 - Nguyễn Huệ Chi.pdf`.
- **Ánh xạ và phạm vi.** Từ PDF 7, số trang sách = số trang PDF + 2. Khoảng xét là trang sách 19–863 (PDF 17–861), có 845 trang. Sau các loại trừ bên dưới còn **795 trang OCR** và **772 trang nạp để dóng hàng**. Bài *Phiến minh* ở PDF 861 vẫn được giữ.
- **Nguồn bổ sung.** PDF 25 (trang sách 27) bị trắng. Nhóm dùng [bản dịch nghĩa bài 3 *Thiền tông chỉ nam tự*](01_nguon/bai_03_thien_tong_chi_nam_tu_dich_nghia.txt) do chị Lưu Như cung cấp qua Google Drive để bù phần dịch bị thiếu.

| Trang PDF | Giai đoạn loại trừ | Nội dung |
| --- | --- | --- |
| 1–16 | Ngoài phạm vi | Bìa, lời giới thiệu, phàm lệ và tiểu dẫn đầu tập |
| 25 | Chọn trang OCR | Trang scan trắng |
| 493–518 | Chọn trang OCR | Nguyên văn Nôm *Cư trần lạc đạo phú* (Trần Nhân Tông) |
| 519–525 | Chọn trang OCR | Nguyên văn Nôm *Đắc thú lâm tuyền thành đạo ca* (Trần Nhân Tông) |
| 688–703 | Chọn trang OCR | Nguyên văn Nôm *Vịnh Vân-yên tự phú* (Huyền Quang) |
| 323–324 | Dóng hàng | Trang khảo đính đã OCR |
| 526–535, 704–714 | Dóng hàng | Chú thích cho các tác phẩm Nôm, đã OCR |
| 862–873 | Ngoài phạm vi | *Giáo tử phú* bằng chữ Nôm (Mạc Đĩnh Chi) |
| 874–965 | Ngoài phạm vi | Khảo đính, sách dẫn và mục lục cuối sách |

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

[TSV](04_dong_hang/VPO_03_parallel.tsv) và [Excel](04_dong_hang/VPO_03_parallel.xlsx) khớp từng ô. Hai tệp sạch khớp từng dòng với TSV. `viet.txt` ưu tiên dịch nghĩa, rồi dịch thơ, rồi dịch âm theo từng dòng. [Báo cáo QA](04_dong_hang/qa_report.json) ghi **0 dòng thiếu vế, 0 lỗi định dạng và 0 cờ sót ký hiệu chú thích**. Tính cả tiêu đề, có 338/5.065 (6,67%) dòng được gắn cờ tự động.

## 3. Phương pháp dóng hàng

### 3.1. Công cụ, mô hình và dữ liệu

**Đầu vào và công cụ.** PyMuPDF kết xuất PDF thành ảnh PNG 300 DPI. OpenCV/Pillow xử lý ảnh và vùng đọc trước khi nhận dạng. PaddleOCR với cấu hình `chinese_cht` đọc chữ Hán phồn thể. VietOCR với mô hình `vgg_transformer` đọc phiên âm Quốc ngữ và các bản dịch tiếng Việt. Hai mô hình được chọn theo hệ chữ của từng vùng. JSON OCR theo trang lưu văn bản và tọa độ hộp chữ để phục vụ dóng và rà soát cùng bản dịch nghĩa bổ sung và cấu hình hiệu đính.

**Đầu ra.** Mã Python làm sạch và dóng từ JSON OCR đã lưu. Bảng kết quả có bốn cột theo thứ tự Hán, Dịch âm, Dịch nghĩa và Dịch thơ, với dòng tiêu đề đặt trước từng bài. TSV dùng UTF-8, không có hàng tên cột. Excel OpenXML có hai sheet `DONG_HANG` và `THONG_KE`. Văn bản sạch gồm hai tệp UTF-8 NFC, mỗi tệp một ngôn ngữ và cùng thứ tự với TSV.

### 3.2. Cách dóng và lý do lựa chọn

Cuốn sách có thơ, kệ, phú và văn xuôi, trong đó có trang in hai cột và tác phẩm kéo dài nhiều trang. Nhóm tách theo tác phẩm và kiểu bố cục để áp dụng đơn vị dóng phù hợp.

1. Nhận diện tiêu đề, thứ tự đọc hai cột và các khối Hán, phiên âm, dịch nghĩa, dịch thơ từ JSON OCR. Áp dụng hiệu đính theo trang và mốc bắt đầu tác phẩm trong `config/book_manifest.json`. Chẳng hạn, các mốc của *Tụng cổ* dùng số trang và tọa độ OCR để phân đoạn.
2. Với thơ và kệ, dóng dòng Hán–âm theo thứ tự, số chữ và âm đọc. Khi cần bù dòng OCR bị sót, dùng quy hoạch động cho phép bỏ qua vị trí thiếu. Với văn xuôi, tách câu hoặc vế câu theo dấu câu, rồi dùng quy hoạch động ghép Hán–dịch nghĩa theo độ dài, điểm neo từ vựng và số đếm. Phân bổ phiên âm theo các đoạn Hán đã ghép. Cột Dịch thơ để trống ở đoạn văn xuôi không có bản thơ.
3. Nạp bản dịch nghĩa bổ sung cho bài 3 và áp dụng [bản hiệu đính theo tác phẩm](../config/vpo03_reviewed_works.json). Nhóm đối chiếu 104 dòng của 11 bài với ảnh nguồn, tăng ròng 54 dòng nội dung.

### 3.3. Kiểm chứng, rủi ro và phương án dự phòng

Chạy kiểm tra bốn cột, so từng ô giữa TSV và Excel, rồi so từng dòng của hai tệp sạch với TSV. Báo cáo QA đánh dấu các dấu hiệu như lệch độ dài hoặc số đếm. Các cờ dùng để chọn dòng đối chiếu, còn đánh giá sai nghĩa cần đọc cả hai vế trên mẫu đối chiếu với bản in.

Thứ tự OCR có thể đảo cột, bỏ sót câu hoặc đưa ghi chú vào bản dịch. Rà riêng đoạn chuyển cột, đoạn chuyển giữa văn xuôi và kệ, và các cụm có nhiều cờ QA. Nếu mất cả một phần nguồn, đối chiếu bản in hoặc bản bổ sung đã ghi nguồn trước khi hiệu đính. Giữ ô trống khi bản in thiếu bản tương ứng. Dùng `[MASK]` cho chữ Hán không đọc được.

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

Ảnh PNG được đặt tên theo số trang PDF. GitHub lưu 9 ảnh mẫu của cuốn này. Hai thư mục `han/` và `viet/` trong `02_ocr_tho/` chứa JSON nhận dạng theo trang.

## 5. Tái lập kết quả

Chạy từ thư mục gốc của repo. Giữ JSON OCR trong `02_ocr_tho/` và phạm vi trang trong [cấu hình sách](../config/book_manifest.json). Giữ thêm bản dịch nghĩa bài 3 và tệp hiệu đính theo tác phẩm ở các đường dẫn trên. Các lệnh dưới đây tái tạo văn bản sạch và bảng dóng hàng từ OCR đã lưu, sau đó kiểm định cả ba bộ. Bước này chạy được trên CPU và ghi lại các tệp đầu ra của VPO_03.

```powershell
python -m pip install -r requirements.txt
python -X utf8 main.py align --book VPO_03
python -X utf8 main.py validate
```

Để chạy lại OCR, đặt đúng PDF nguồn trong `raw_data/` và cài PaddlePaddle, PaddleOCR, VietOCR cùng OpenCV tương thích với môi trường. Trích ảnh theo danh sách trang của bốn thành viên trong `config/member_splits.json` để giữ đủ phạm vi OCR, kể cả các trang bị bỏ ở bước dóng hàng. Chạy trên bản sao để giữ bộ JSON gốc dùng đối chiếu. Phiên bản thư viện và trọng số OCR có thể ảnh hưởng kết quả nhận dạng.

```powershell
foreach ($member in 'hieu', 'khanh', 'khoa', 'kin') {
    python -X utf8 main.py extract --book VPO_03 --member $member --dpi 300
}
python -X utf8 main.py ocr --book VPO_03
```

Sau đó chạy lại `align` và `validate` ở trên.
