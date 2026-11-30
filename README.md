# Zh-Vi Corpus Building

Đồ án Xử lý ngôn ngữ tự nhiên

Xây dựng kho ngữ liệu song ngữ văn học Hán – Việt (thơ ca & văn xuôi) cấp câu/đoạn (dóng hàng Hán - Việt).

- **Mã nhóm**: `CV04` — Trần Trung Hiếu *(Nhóm trưởng)*, Lê Gia Khánh, Phạm Chấn Khoa, Cái Hoàng Bảo Kin
- **Hướng dẫn**: Chị **Lưu Như** | **Hạn nộp**: `30/11`

---

## 1. Kết quả bàn giao

Ba bộ PDF scan có 1.584 trang OCR. Bản nộp giữ bốn cột **Hán – Dịch âm – Dịch nghĩa – Dịch thơ** và ghi hai cách đếm.

| Tác phẩm | Trang OCR | Trang đầu vào dóng hàng | Dòng gồm tiêu đề | Tiêu đề | Dòng nội dung | Cờ QA ở thân bài |
| :-- | --: | --: | --: | --: | --: | --: |
| [CV04_VPO_01](CV04_VPO_01/README.md) | 375 | 375 | 1.259 | 25 | 1.234 | 39/1.234 |
| [CV04_VPO_02](CV04_VPO_02/README.md) | 414 | 408 | 2.170 | 175 | 1.995 | 66/1.995 |
| [CV04_VPO_03](CV04_VPO_03/README.md) | 795 | 772 | 5.065 | 284 | 4.781 | 329/4.781 |
| **Tổng** | **1.584** | **1.555** | **8.494** | **484** | **8.010** | **434/8.010 (5.42%)** |

> **Phân công đóng góp**: Khoa `398` trang (`origin/khoa`), Hiếu `397` trang (`origin/hieu`), Khánh `396` trang (`khanh`), Kin `393` trang (`kin`). Chi tiết tại [`docs/3_PHAN_CONG_4_NGUOI.md`](docs/3_PHAN_CONG_4_NGUOI.md).

---

## 2. Cấu Trúc Thư Mục

```text
.
├── main.py                           # CLI: extract, stage, ocr, align, run, validate, web
├── requirements.txt                  # PyMuPDF, openpyxl, Pillow, streamlit (+ tùy chọn GPU)
├── config/
│   ├── book_manifest.json            # Ánh xạ VPO_01..03, lệch trang, phạm vi hợp lệ & loại trừ
│   └── member_splits.json            # Bảng chia 1.583 trang cho 4 thành viên (+ PDF 7 ở VPO_01)
├── raw_data/                         # (git-ignored) 3 PDF gốc, Thông tin dữ liệu.png, Thiền Tông Chỉ Nam Tự.txt
├── CV04_VPO_01/                      # 01_nguon/, 02_ocr_tho/, 03_text_sach/, 04_dong_hang/, README.md
├── CV04_VPO_02/                      # (tương tự, Phần Ba PDF 134..547)
├── CV04_VPO_03/                      # (tương tự + bai_03_thien_tong_chi_nam_tu_dich_nghia.txt bù trang 25)
├── src/                              # 14 module pipeline: pdf_extractor, ocr_engine, ocr_disambiguator,
│                                     # text_cleaner, phonetic_verifier, work_segmenter, aligner,
│                                     # poetic_aligner, semantic_scorer, word_aligner, exporter_and_qa,
│                                     # workbench_editor, corpus_pipeline, pipeline_runner
├── web_app/app.py                    # Streamlit CAT Workbench (xem tiến độ, sửa/ghép/xóa, đối soát ảnh)
├── docs/                             # 1_KIEM_KE_NGUON.md, 2_THONG_KE_BO_SUNG.md, 3_PHAN_CONG_4_NGUOI.md,
│                                     # Hướng dẫn dóng hàng Hán-Việt.pdf, Hướng dẫn dóng hàng dịch âm.docx, reference/
└── tests/test_suite.py               # 10 unit & integration tests
```

---

## 3. Quy Chuẩn Kỹ Thuật & 5 Tiêu Chí Phương Pháp (Mục 9)

- **Định dạng 4 cột chuẩn**: `Hán` | `Dịch âm` | `Dịch nghĩa` | `Dịch thơ`. Mỗi bài có **1 dòng tiêu đề riêng** trước thân bài; cột khuyết ở nguyên bản để `""` (như *Thu dạ hoài ngâm* thiếu `Dịch nghĩa`, văn xuôi thiếu `Dịch thơ`).
- **Đồng bộ tệp bàn giao**: `.tsv` (UTF-8, không header, phân tách `\t`) khớp 100% với sheet `DONG_HANG` (hàng 1 là tiêu đề 4 cột) của `.xlsx` kèm sheet `THONG_KE`. `03_text_sach/{han,viet}.txt` chuẩn `UTF-8 NFC`, đồng bộ 1-1 theo dòng với `.tsv` (khi chạy `align`).
- **5 tiêu chí phương pháp đề xuất**:
  1. *Lý do chọn*: `PyMuPDF` (300 DPI đa nền tảng), `PaddleOCR chinese_cht` + `VietOCR vgg_transformer`, khử nhầm nét Hán bằng `Phiên âm` (`M.E.D. Levenshtein` $S_1 \cap S_2$, `105` cụm nhầm nét, `764` mục từ điển Hán–Việt lõi), tách mệnh đề song hành văn xuôi/biền ngẫu và DP Gale-Church + neo từ vựng/số đếm.
  2. *Đầu vào / Đầu ra*: 3 PDF scan và bản dịch bổ sung VPO_03. Mỗi cuốn có ảnh, OCR thô, văn bản sạch, bảng dóng hàng và báo cáo QA.
  3. *Kiểm chứng*: So khớp TSV, XLSX và hai tệp văn bản sạch. Các cờ tự động về độ dài, số đếm và cấu trúc giúp chọn dòng đối soát scan.
  4. *Rủi ro & dự phòng*: Cắt header 7%, lọc đường kẻ chú thích (`VPO_02`), bù trang trắng `PDF 25` (`VPO_03`), hỗ trợ bảo toàn `[MASK]`/`□` và chỉnh sửa tay qua CAT Workbench.
  5. *Tái lập*: Cấu hình tập trung ở `config/`, xuất `.xlsx` thuần thư viện chuẩn Python (zero-dependency), chạy lại qua `main.py`.

---

## 4. Lệnh Chạy Nhanh

```powershell
python main.py extract --member khanh --dpi 300   # Trích xuất ảnh 300 DPI theo thành viên (khoa/hieu/khanh/kin)
python main.py align --book ALL                   # Dóng hàng 4 cột từ toàn bộ JSON trong 02_ocr_tho/
python main.py validate                           # Kiểm định QA & đối chiếu TSV == XLSX trên CV04_VPO_01..03
python -m unittest discover -s tests -v           # Chạy 10 bài test tự động (cô lập trong thư mục tạm)
python main.py web                                # Mở giao diện Streamlit CAT Workbench
```

> **Lưu ý**: Không chạy `python main.py run` trên thư mục gốc vì lệnh này ghi đè `CV04_VPO_01..03/` bằng bộ dữ liệu mẫu Pilot (`32/8/15` dòng).

---

## 5. Định Dạng Bài Nộp

### 5.1. Nộp gì?

| Hạng mục | Nội dung |
| :--- | :--- |
| **3 thư mục dữ liệu** | `CV04_VPO_01/`, `CV04_VPO_02/`, `CV04_VPO_03/` (mỗi mã tác phẩm 1 thư mục) |
| **Mã nguồn tái lập** | `src/`, `config/`, `web_app/`, `tests/`, `main.py`, `requirements.txt` (hoặc link GitHub) |
| **Tài liệu** | `README.md` (gốc + từng thư mục), `docs/` (kiểm kê nguồn, thống kê bổ sung, phân công) |

### 5.2. Cấu trúc bắt buộc mỗi thư mục `CV04_VPO_0x/`

```text
CV04_VPO_0x/
├── 01_nguon/        # Ảnh scan gốc (PNG 300 DPI, đặt tên theo số trang PDF)
├── 02_ocr_tho/      # Kết quả OCR thô: han/*.json, viet/*.json
├── 03_text_sach/    # han.txt, viet.txt (UTF-8 NFC, mọi bài chung 1 file, có tiêu đề bài)
├── 04_dong_hang/    # VPO_0x_parallel.tsv + VPO_0x_parallel.xlsx (+ qa_report.json)
└── README.md        # Phương pháp, công cụ, số liệu thống kê
```

### 5.3. Yêu cầu file dóng hàng (`04_dong_hang/`)

- **Tên file**: `<MA_TAC_PHAM>_parallel.tsv` và `<MA_TAC_PHAM>_parallel.xlsx`.
- **4 cột cố định**: `Hán` | `Dịch âm` | `Dịch nghĩa` | `Dịch thơ`; cột nào nguyên bản không có thì để trống.
- **Tiêu đề bài**: Mỗi bài có 1 dòng tiêu đề riêng ngay trước nội dung, các thành phần đặt đúng cột.
- **`.tsv`**: UTF-8, mỗi cặp 1 dòng, phân tách đúng 1 ký tự TAB, không dòng tiêu đề cột.
- **`.xlsx`**: Sheet `DONG_HANG` (hàng 1 là tên 4 cột), nội dung khớp 100% với `.tsv`; không gộp ô, không dòng trống, không cột STT.
- **Chữ mờ/khuyết**: Đánh dấu [MASK] theo ảnh nguồn. Các chỗ hiệu đính đã so ảnh được ghi theo trang trong config/book_manifest.json.

### 5.4. Chỉ tiêu & quy tắc đóng gói

- **Số lượng**: Mục tiêu 8.000 cặp toàn nhóm và 2.000 cặp mỗi người. Bản nộp có **8.494 dòng gồm tiêu đề** và **8.010 dòng nội dung**. Bảng phân công ghi số trang, chưa ghi số cặp theo người.
- **Chất lượng**: Ngưỡng lỗi theo hướng dẫn là 30% trên mẫu đối soát. Cờ QA tự động và số dòng tiêu đề được báo trong sheet THONG_KE và qa_report.json.
- **Không chứa**: mật khẩu, token/API key (`kaggle.json`, `.env`), thư mục tạm (`.venv/`, `staging/`, `__pycache__/`).
- **Không đặt tên** kiểu `final`, `final2`, `final_new`.
- **Hạn nộp**: `30/11`.
