# Kiểm Kê Nguồn Dữ Liệu Song Ngữ Hán – Việt (Nhóm CV04 — Bước 1 & 2)

Đối chiếu theo [`Hướng dẫn dóng hàng Hán-Việt.pdf`](H%C6%B0%E1%BB%9Bng%20d%E1%BA%ABn%20d%C3%B3ng%20h%C3%A0ng%20H%C3%A1n-Vi%E1%BB%87t.pdf) và phân công `CV04` (`raw_data/Thông tin dữ liệu.png`).

## 1. Bảng Kiểm Kê 3 Bộ Sách

| Trường | `CV04_VPO_01` (`VPO_01`) | `CV04_VPO_02` (`VPO_02`) | `CV04_VPO_03` (`VPO_03`) |
| :--- | :--- | :--- | :--- |
| **Tên tài liệu** | *Hán Văn Tinh Túy* (Lãng Nhân) | *Thể loại từ Việt Nam thời trung đại: Văn bản – Tác giả – Tác phẩm* (Phạm Văn Ánh) | *Thơ văn Lý–Trần*, Tập II, Quyển Thượng (Nguyễn Huệ Chi chủ biên) |
| **Tệp gốc (`raw_data/`)** | `Hán văn tinh tuý - Lãng Nhân.pdf` | `Thể loại từ VN thời trung đại - Phạm Văn Ánh.pdf` | `Thơ văn Lý-Trần tập 2 - Nguyễn Huệ Chi.pdf` |
| **Định dạng** | PDF Scan (`386` tr) | PDF Scan (`645` tr, text layer lỗi chữ Hán) | PDF Scan (`965` tr) |
| **Phạm vi hợp lệ** | Sách `1..375` (`PDF 7..381`, **375 trang**, gồm trang chẵn Hán–âm–nghĩa và trang lẻ tiêu đề hoặc dịch thơ) | Từ đầu Phần Ba đến ba trang đầu Phụ lục 2 (sách 127–540, PDF 134–547), **414 trang OCR**. Bỏ các trang 378–380 thiếu nguyên văn và 545–547 là bảng Phụ lục 2, còn **408 trang đầu vào dóng hàng**. | Sách 19–863 (PDF 17–861), **795 trang OCR** và **772 trang đầu vào dóng hàng**. Xem loại trừ ở mục 2. |
| **Công thức lệch trang** | `pdf_page = book_page + 6` | `pdf_page = book_page + 7` *(sách `1..593`)* | `book_page = pdf_page + 2` *(từ `PDF 7`)* |
| **Ghi chú xử lý** | Bài *Thạch Hào lại* (`PDF 100`) và *Thu dạ hoài ngâm* (`PDF 367..381`) để trống cột Dịch nghĩa | Phần Một, Phần Hai (PDF 8–133) và các trang PDF 548–645 nằm ngoài phạm vi OCR. Phụ lục 3 (PDF 552–604) gồm ảnh nguyên bản chữ Hán và được dùng để kiểm kê. [Các bài khuyết và nguồn ảnh](2_THONG_KE_BO_SUNG.md) | Bổ sung bản dịch nghĩa bài 3 (*Thiền tông chỉ nam tự*) bù trang 25 trắng từ tệp của chị Lưu Như |

## 2. Các trang loại trừ ở VPO_03

Khoảng PDF 17–861 có 845 trang. Lượt OCR đã lưu bỏ PDF 25 (trang trắng), 493–525 và 688–703, còn 795 trang. PDF 493–495 có phiên âm và bản dịch cuối bài *Thầy trò hỏi đáp* trước phần Nôm. Đợt hiệu đính dùng trực tiếp các trang in này để khôi phục đoạn cuối và lưu ba ảnh nguồn tại thư mục dữ liệu VPO_03. Bước dóng hàng tự động bỏ thêm PDF 323–324, 526–535 và 704–714, còn 772 trang đầu vào. PDF 862–873 nằm ngoài phạm vi xử lý. Bài *Phiến minh* ở PDF 861 được giữ.

[Cấu hình phạm vi](../config/book_manifest.json) · [README VPO_03](../CV04_VPO_03/README.md)

## 3. Quy chuẩn đầu ra
- **Cấu trúc 4 cột**: `Hán` – `Dịch âm` – `Dịch nghĩa` – `Dịch thơ`, có dòng tiêu đề riêng trước mỗi bài; cột khuyết để `""`.
- **Chữ mờ/khuyết**: Chuẩn hóa ký hiệu chữ khuyết thành `[MASK]`.
- **Đối soát lại với bản in.** Hiệu đính theo cụm Hán–Việt có số trang nguồn. Mỗi cụm giữ cùng phạm vi nội dung giữa các vế và có thể tách hoặc ghép lại theo câu thực tế. Các cụm hiệu đính được ghi theo số dòng TSV sau khi xuất.
- **Cấu trúc mỗi thư mục `CV04_VPO_01..03/`**: `01_nguon/` (ảnh 300 DPI), `02_ocr_tho/{han,viet}/` (JSON OCR thô), `03_text_sach/{han,viet}.txt` (UTF-8 NFC, toàn bộ bài trong 1 file), `04_dong_hang/<MA>_parallel.{tsv,xlsx}` + `qa_report.json` + `word_coverage_report.json`, và `README.md`.
