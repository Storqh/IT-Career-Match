# Hướng Dẫn Tạo Bảng Trello Khớp 100% Với Báo Cáo Đồ Án (14 Tuần / 7 Sprints)

Tài liệu này giúp **Nhóm 4** tạo nhanh bảng Trello đồng bộ 1–1 với **Chương 2** trong báo cáo Word đen trắng chuẩn SIU (`Bao_Cao_Do_An_IT_Career_Match.docx`) và tệp CSV đi kèm (`Trello_Board_IT_Career_Match_14Tuan.csv`).

## 1. Thông tin tổng quan dự án
- **Tên đề tài:** Hệ thống gợi ý việc làm cá nhân hóa cho sinh viên IT tích hợp AI (IT Career Match)
- **Môn học:** Một số vấn đề trong Công nghệ Phần mềm (SIU, HK1 2026–2027)
- **Giảng viên hướng dẫn:** ThS. Nguyễn Thủy An
- **Nhóm thực hiện (Nhóm 4):** Trần Quốc Huy (73 SP), Nguyễn Thạch Lê Hoàn (34 SP), Nguyễn Văn Phú Bình (31 SP), Nguyễn Quang (14 SP)
- **Kho mã nguồn GitHub:** https://github.com/Storqh/IT-Career-Match
- **Live Demo (Render):** https://it-career-match.onrender.com
- **URL Trello giữ chỗ (cần thay bằng URL thật):** `https://trello.com/b/1qpoYKdH`
- **Tổng khối lượng:** **7 Sprints (Tuần 1 – Tuần 14)** | **56 thẻ (`SP1-01` → `SP7-08`)** | **152 / 152 Story Points (Done 100%)**

## 2. Bước 1 — Tạo 5 danh sách (Lists) chuẩn Scrum
| STT | Tên List trên Trello | Quy tắc vận hành |
| :---: | :--- | :--- |
| 1 | **Product Backlog** | Chứa toàn bộ User Stories, ý tưởng nâng cấp và các hạng mục chưa phân vào Sprint. |
| 2 | **Sprint Backlog** | Các thẻ đã được chọn vào Sprint hiện tại (2 tuần) kèm Story Points và tiêu chí hoàn thành. |
| 3 | **In Progress** | Các thẻ đang được thành viên phát triển code, huấn luyện AI hoặc thiết kế giao diện (giới hạn WIP ≤ 2 thẻ/người). |
| 4 | **Review / Testing** | Các thẻ đã có Pull Request, đang chờ Review code chéo và kiểm thử pytest / kiểm thử giao diện. |
| 5 | **Done** | Các thẻ thỏa mãn Definition of Done (DoD), đã merge vào main, pass kiểm thử và sẵn sàng demo. |

## 3. Bước 2 — Tạo 6 nhãn (Labels) phân loại thẻ
| STT | Tên Label | Phạm vi áp dụng |
| :---: | :--- | :--- |
| 1 | `AI/ML` | Các thuật toán AI, ML, NLP, embeddings, xếp hạng và giải thích |
| 2 | `Backend` | Flask Blueprints, logic nghiệp vụ, API JSON, tích hợp email Brevo |
| 3 | `Database` | Thiết kế schema PostgreSQL 16, migration, chỉ mục, connection pool |
| 4 | `Frontend` | Giao diện HTML/CSS/Bootstrap 5.3, Dark Mode, biểu đồ Chart.js |
| 5 | `Security` | Xác thực bcrypt, CSRF, HTTP headers, Rate Limiter, OWASP Top 10 |
| 6 | `QA/Docs` | Kiểm thử pytest, UI E2E, tài liệu báo cáo, Trello, slide thuyết trình |

## 4. Bước 3 — Import nhanh 56 thẻ từ tệp CSV
1. Tạo một **Trello Board** mới tên `IT Career Match — Nhóm 4 (14 Tuần)`.
2. Tạo đủ 5 cột (`Product Backlog`, `Sprint Backlog`, `In Progress`, `Review / Testing`, `Done`).
3. Import tệp `Trello_Board_IT_Career_Match_14Tuan.csv` (mã hóa UTF-8 chuẩn Blue Cat Importer, single-line `QUOTE_ALL`, có sẵn `Checklist` trong cả cột riêng lẫn `Description`) bằng Power-Up *Import to Trello by Blue Cat*.
4. Bỏ thêm 4 thẻ hướng phát triển tương lai vào cột `Product Backlog` để cột không trống và khớp mục *Hướng phát triển* trong báo cáo:
   - `[Future] Mở rộng dataset > 1.000 CV thật`
   - `[Future] Gợi ý lai Collaborative + Content-Based`
   - `[Future] Chatbot RAG & chấm điểm bố cục CV (ATS)`
   - `[Future] Thiết lập CI/CD GitHub Actions & lưu CV trên S3`
5. Vào **Share → Public** → **Copy link** (`https://trello.com/b/...`) trên bảng Trello.
6. Mở `Bao_Cao_Do_An_IT_Career_Match.docx` → nhấn **Ctrl + H** → thay `https://trello.com/b/1qpoYKdH` bằng link bảng Trello thật, sau đó xóa highlight vàng nếu còn.

## 5. Bảng tổng hợp 7 Sprints (Tuần 1 – Tuần 14)
| Sprint | Thời gian | Số thẻ | Tổng SP | Mục tiêu chính (Sprint Goal) |
| :---: | :---: | :---: | :---: | :--- |
| **Sprint 1** | Tuần 1 – Tuần 2 | 8 | 19 SP | Khảo sát bài toán, chốt yêu cầu, thiết kế BFD/Use Case/ERD/State/Activity và khởi tạo khung dự án Flask + PostgreSQL 16 + Trello/Git. |
| **Sprint 2** | Tuần 3 – Tuần 4 | 8 | 21 SP | Xây dựng phân hệ xác thực an toàn (OTP email Brevo, bcrypt, CSRF, quên mật khẩu HMAC) và quản lý hồ sơ sinh viên. |
| **Sprint 3** | Tuần 5 – Tuần 6 | 8 | 21 SP | Hoàn thiện CRUD tin tuyển dụng, tìm kiếm/lọc 5 tiêu chí, phân trang, lưu yêu thích, nộp đơn và upload CV PDF/DOCX. |
| **Sprint 4** | Tuần 7 – Tuần 8 | 8 | 22 SP | Xây dựng lõi NLP/ML: tiền xử lý giữ +, #, ., từ điển 266 kỹ năng + 126 aliases, và mô hình phân loại 7 nhóm nghề IT. |
| **Sprint 5** | Tuần 9 – Tuần 10 | 8 | 24 SP | Hoàn thiện bộ máy gợi ý AI lõi: so khớp ngữ nghĩa 3 tầng, cache 277 vectors, xếp hạng đa tín hiệu 6 tiêu chí và pipeline batch SQL. |
| **Sprint 6** | Tuần 11 – Tuần 12 | 8 | 23 SP | Xây dựng Skill Gap v3 (chứng cứ ±50 chữ, log1p priority), Explainable AI tiếng Việt, lộ trình học 3 giai đoạn và Chatbot ngữ cảnh. |
| **Sprint 7** | Tuần 13 – Tuần 14 | 8 | 22 SP | Hoàn thiện phân hệ Admin, siết bảo mật OWASP (6 HTTP headers, CSV sanitization), sửa lỗi QA, deploy Render và bàn giao báo cáo/slide. |
| **TỔNG** | **Tuần 1 – Tuần 14** | **56** | **152 SP** | **Hoàn thành 100%** |

## 6. Chi tiết 56 thẻ Trello & Checklist copy-paste

### Sprint 1 (Tuần 1 – Tuần 2) — 19 SP
- **Sprint Goal:** Khảo sát bài toán, chốt yêu cầu, thiết kế BFD/Use Case/ERD/State/Activity và khởi tạo khung dự án Flask + PostgreSQL 16 + Trello/Git.
- **Review:** Hoàn thành khung dự án chạy được trên Docker PostgreSQL 16 (cổng 5433→5432), bảng Trello 5 cột, tài liệu đặc tả yêu cầu và bộ sơ đồ BFD/Use Case/ERD/State/Activity.
- **Retrospective:** Thống nhất quy ước nhánh Git (feature/* → current → main) và giới hạn WIP ≤ 2 thẻ/người giúp tránh xung đột merge sớm.

#### `SP1-01` — Khảo sát nghiệp vụ & xác định phạm vi đề tài (`QA/Docs` | 2 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `docs/bao-cao-khao-sat`)
- [x] Phỏng vấn nhanh khó khăn sinh viên IT khi tìm việc
- [x] Xác định mục tiêu 8 module AI/ML/NLP
- [x] Chốt phạm vi 14 tuần (7 Sprints)

#### `SP1-02` — Thiết lập bảng Trello 5 cột & GitHub repository (`QA/Docs` | 1 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `GitHub + Trello Board`)
- [x] Tạo 5 danh sách chuẩn Scrum trên Trello
- [x] Tạo 6 nhãn AI/ML, Backend, Database, Frontend, Security, QA/Docs
- [x] Thiết lập repo Storqh/IT-Career-Match và .gitignore

#### `SP1-03` — Phân tích 44 yêu cầu (R1.1–R4.8) & ưu tiên MoSCoW (`QA/Docs` | 3 SP | Nguyễn Quang | Cột: **Done** | Đầu ra: `Đặc tả SRS Chương 3`)
- [x] Viết 35 User Stories cho Guest, Student, Admin
- [x] Phân nhóm Must/Should/Could Have
- [x] Định nghĩa 5 NFR cốt lõi

#### `SP1-04` — Vẽ sơ đồ BFD, Use Case tổng quát, State & Activity (`QA/Docs` | 3 SP | Nguyễn Quang | Cột: **Done** | Đầu ra: `bw01, bw02, bw06`)
- [x] Hoàn thiện BFD 6 phân hệ / 16 chức năng
- [x] Xác định 3 tác nhân Student, Admin, Brevo Email
- [x] Vẽ biểu đồ State (OTP/Đơn) & Activity luồng AI

#### `SP1-05` — Thiết kế ERD 13 bảng PostgreSQL & chuẩn hóa 3NF (`Database` | 3 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `database/schema.sql`)
- [x] Xác định khóa chính, khóa ngoại và bảng trung gian N-N
- [x] Kiểm tra dạng chuẩn 1NF → 2NF → 3NF
- [x] Thiết kế 6 ràng buộc CHECK và 25+ indexes

#### `SP1-06` — Khởi tạo Docker Compose PostgreSQL 16 & venv Python (`Database` | 2 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `docker-compose.yml`)
- [x] Cấu hình container postgres:16 ánh xạ 5433:5432
- [x] Tạo requirements.txt và môi trường ảo .venv
- [x] Viết database/connection_pool.py dùng psycopg_pool

#### `SP1-07` — Dựng khung Flask Application Factory & 6 Blueprints (`Backend` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `app/__init__.py`)
- [x] Tổ chức routes/auth, profile, jobs, cv, chatbot, admin
- [x] Thiết lập config.py đọc biến môi trường .env
- [x] Chạy thành công app.py trang chủ HTTP 200

#### `SP1-08` — Thiết kế Wireframe & bộ giao diện nền Bootstrap 5.3 (`Frontend` | 2 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `app/templates/base.html`)
- [x] Thiết kế bố cục 3 vùng responsive
- [x] Xây dựng navbar, footer và trang lỗi 403/404/500
- [x] Tích hợp chuyển chế độ Sáng/Tối (Dark Mode)


### Sprint 2 (Tuần 3 – Tuần 4) — 21 SP
- **Sprint Goal:** Xây dựng phân hệ xác thực an toàn (OTP email Brevo, bcrypt, CSRF, quên mật khẩu HMAC) và quản lý hồ sơ sinh viên.
- **Review:** Sinh viên đăng ký, xác thực OTP 6 số, đăng nhập bcrypt, quên/đặt lại mật khẩu an toàn và quản lý đầy đủ hồ sơ cá nhân cùng kỹ năng.
- **Retrospective:** Tự phát hiện sớm rủi ro CSRF và enum email nên tách riêng utils/security.py ngay từ Sprint 2 để dùng chung toàn dự án.

#### `SP2-01` — Migration tạo 13 bảng PostgreSQL & dữ liệu mẫu skills (`Database` | 3 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `scripts/migrate_schema.py`)
- [x] Áp dụng khóa ngoại ON DELETE CASCADE
- [x] Tạo UNIQUE constraint cho email, skill_name
- [x] Chạy thử rollback/idempotent trên Docker

#### `SP2-02` — Cài đặt Đăng ký & xác thực OTP 6 số qua Brevo API (`Backend` | 3 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `app/routes/auth.py`)
- [x] Sinh OTP ngẫu nhiên 6 số, hết hạn 10 phút
- [x] Cooldown 60 giây cho POST /resend-otp
- [x] Gửi email qua Brevo Transactional API

#### `SP2-03` — Cài đặt Đăng nhập bcrypt & tự nâng cấp hash cũ (`Security` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `app/routes/auth.py`)
- [x] Băm mật khẩu bằng bcrypt khi đăng ký
- [x] Tự migrate mật khẩu hash cũ sang bcrypt khi login
- [x] Chuyển POST /logout có kiểm tra CSRF

#### `SP2-04` — Quên & Đặt lại mật khẩu với HMAC-SHA256 fingerprint (`Security` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `utils/security.py`)
- [x] Chống dò email (anti-enumeration) ở /forgot-password
- [x] Tạo token chứa password_fingerprint HMAC-SHA256
- [x] Tự vô hiệu link reset sau khi đổi mật khẩu

#### `SP2-05` — Kích hoạt CSRF toàn cục & InMemoryRateLimiter (`Security` | 2 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `utils/security.py`)
- [x] Sinh csrf_token cho form và header X-CSRFToken
- [x] Giới hạn tần suất login, register, OTP, forgot
- [x] Trả HTTP 429 khi vượt ngưỡng spam

#### `SP2-06` — Xây dựng trang Dashboard & chỉnh sửa Student Profile (`Backend` | 3 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `app/routes/profile.py`)
- [x] Cập nhật phone, address, university, graduation_year, gpa
- [x] Validate liên kết linkedin/github/portfolio qua is_safe_http_url
- [x] Lưu bio và ảnh đại diện

#### `SP2-07` — Quản lý kỹ năng cá nhân (student_skills) thêm/xóa (`Frontend` | 2 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `app/templates/profile/`)
- [x] Giao diện tìm & chọn kỹ năng chuẩn hóa
- [x] Hiển thị thẻ kỹ năng và nút xóa có CSRF
- [x] Cập nhật không gây lỗi trùng khóa

#### `SP2-08` — Viết kiểm thử Auth, Profile & kiểm chứng bảo mật cơ bản (`QA/Docs` | 2 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `tests/test_qa_fixes.py`)
- [x] Kiểm tra trùng email, OTP sai/hết hạn, cooldown
- [x] Xác nhận POST thiếu CSRF bị chặn HTTP 403
- [x] Ghi nhận kết quả kiểm thử Sprint 2


### Sprint 3 (Tuần 5 – Tuần 6) — 21 SP
- **Sprint Goal:** Hoàn thiện CRUD tin tuyển dụng, tìm kiếm/lọc 5 tiêu chí, phân trang, lưu yêu thích, nộp đơn và upload CV PDF/DOCX.
- **Review:** Sinh viên duyệt, lọc, lưu, nộp đơn việc làm mượt mà; tải CV PDF/DOCX ≤ 5MB hoặc dán văn bản thành công, sẵn sàng đầu vào cho AI.
- **Retrospective:** Cần lưu thêm trường updated_at ở bảng jobs và applications; đã lên kế hoạch migration sửa schema cho Sprint sau.

#### `SP3-01` — Xây dựng danh sách việc làm, tìm kiếm & lọc 5 tiêu chí (`Backend` | 3 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `app/routes/jobs.py`)
- [x] Lọc kết hợp ngành, địa điểm, loại hình, cấp bậc, lương
- [x] Tìm kiếm từ khóa dùng truy vấn tham số hóa psycopg3
- [x] Phân trang 9 tin/trang

#### `SP3-02` — Trang chi tiết việc làm & API tìm kiếm JSON (`Frontend` | 2 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `app/templates/jobs/`)
- [x] Hiển thị đầy đủ mô tả, yêu cầu, dải lương, kỹ năng
- [x] Tạo endpoint GET /jobs/api/search
- [x] Xử lý trạng thái rỗng khi không có tin phù hợp

#### `SP3-03` — Lưu yêu thích (favourites) & Nộp đơn ứng tuyển (`Backend` | 3 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `app/routes/jobs.py`)
- [x] Toggle POST /jobs/<id>/favourite
- [x] Chọn CV đã tải và tạo applications (status=pending)
- [x] Trang /jobs/my-applications và /my-favourites

#### `SP3-04` — Xây dựng CRUD Jobs cho Admin (5 routes) (`Backend` | 3 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `app/routes/jobs.py`)
- [x] Tạo, sửa, xóa và toggle trạng thái active/inactive
- [x] Gắn danh sách kỹ năng required/preferred vào job_skills
- [x] Bảo vệ bằng @admin_required

#### `SP3-05` — Module đọc CV đa định dạng PDF & DOCX (ai/cv_parser.py) (`AI/ML` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/cv_parser.py`)
- [x] Cài đặt read_pdf dùng pypdf.PdfReader (L4–L15)
- [x] Cài đặt read_docx dùng python-docx (L16–L27)
- [x] Xử lý file lỗi hoặc PDF chỉ có ảnh

#### `SP3-06` — Upload CV an toàn ≤ 5MB & dán text thủ công (`Security` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `app/routes/cv.py`)
- [x] Chỉ chấp nhận phần mở rộng PDF/DOCX ≤ 5MB
- [x] Chuẩn hóa tên file bằng safe_upload_filename
- [x] Hỗ trợ /cv/parse-text và /cv/api/parse-text

#### `SP3-07` — Giao diện quản lý CV cá nhân (my-cvs, xem, xóa) (`Frontend` | 2 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `app/templates/cv/`)
- [x] Hiển thị danh sách CV đã tải kèm ngày tải
- [x] Xem chi tiết văn bản và kỹ năng đã tách
- [x] Xóa CV kèm xác nhận & kiểm tra quyền sở hữu

#### `SP3-08` — Viết bộ kiểm thử upload CV (tests/test_cv_upload.py) (`QA/Docs` | 2 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `tests/test_cv_upload.py`)
- [x] Test PDF/DOCX hợp lệ
- [x] Test chặn file .exe và file > 5MB
- [x] Test dán text rỗng báo lỗi rõ ràng


### Sprint 4 (Tuần 7 – Tuần 8) — 22 SP
- **Sprint Goal:** Xây dựng lõi NLP/ML: tiền xử lý giữ +, #, ., từ điển 266 kỹ năng + 126 aliases, và mô hình phân loại 7 nhóm nghề IT.
- **Review:** Tách kỹ năng chính xác qua 10 edge cases khó (C++, C#, Node.js, Java vs JavaScript, MySQL vs SQL); CareerClassifier đạt 83.64% Accuracy trên 55 mẫu test.
- **Retrospective:** Nhóm nhận thấy dataset còn mất cân bằng (Other IT: 99 so với AI/ML: 15), do đó áp dụng class_weight='balanced' và đặt ngưỡng tin cậy 0.6.

#### `SP4-01` — Tiền xử lý văn bản giữ +, #, . (ai/text_preprocessing.py) (`AI/ML` | 2 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/text_preprocessing.py`)
- [x] Chuyển chữ thường, xóa email & URL
- [x] Regex r'[^a-zA-Z0-9+#.\s]' giữ C++, C#, .NET, Node.js
- [x] Chuẩn hóa khoảng trắng dư thừa

#### `SP4-02` — Xây dựng từ điển 266 kỹ năng IT & 126 aliases (`AI/ML` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/skill_extractor.py`)
- [x] Soạn 277 mục / 266 kỹ năng duy nhất thuộc 11 nhóm
- [x] Thêm 126 biến thể viết tắt (k8s, ts, sklearn, reactjs...)
- [x] Rà soát loại bỏ từ trùng và mơ hồ

#### `SP4-03` — Biên dịch regex word-boundary chống lỗi substring (`AI/ML` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/skill_extractor.py`)
- [x] Hàm _build_skill_pattern() xử lý ký tự đặc biệt +, #, .
- [x] Đảm bảo 'javascript' không khớp nhầm 'java'
- [x] Đảm bảo 'rustacean' trả rỗng []

#### `SP4-04` — Thu thập & làm sạch dataset 275 CV (7 nhóm nghề) (`AI/ML` | 3 SP | Nguyễn Quang | Cột: **Done** | Đầu ra: `data/career_preprocessed.csv`)
- [x] Từ 289 dòng thô làm sạch còn 275 dòng hợp lệ
- [x] Gán nhãn chuẩn 7 nhóm nghề IT
- [x] Thống kê phân bố: Other IT 99 → AI/ML 15

#### `SP4-05` — Huấn luyện CareerClassifier (TF-IDF + Logistic Regression) (`AI/ML` | 4 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/career_classifier.py`)
- [x] Tách 80/20 có phân tầng stratify=y trước fit_transform
- [x] Cấu hình max_features=2000, ngram_range=(1,2)
- [x] Bật class_weight='balanced', max_iter=1000

#### `SP4-06` — Đánh giá mô hình & thiết lập confidence_threshold = 0.6 (`AI/ML` | 2 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `models/career_classifier.joblib`)
- [x] Đạt Accuracy 83.64% (46/55), F1 weighted 83.43%
- [x] Trả None nếu xác suất < 0.6 để tránh cộng nhầm điểm
- [x] Cung cấp predict_top_k(text, k=3)

#### `SP4-07` — Tích hợp tách kỹ năng tự động khi Upload/Dán CV (`Backend` | 2 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `app/routes/cv.py`)
- [x] Lưu raw_text, extracted_text và extracted_skills vào bảng cvs
- [x] Đồng bộ gợi ý kỹ năng mới sang giao diện CV
- [x] Cho phép người dùng rà soát kỹ năng sau khi tách

#### `SP4-08` — Viết kiểm thử Skill Extractor & Career Classifier (`QA/Docs` | 3 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `tests/test_skill_extractor.py`)
- [x] Test 10 edge cases Java/JS, SQL/MySQL, C++/C#
- [x] Test pipeline train/predict/predict_top_k
- [x] Lưu kết quả 100% pass


### Sprint 5 (Tuần 9 – Tuần 10) — 24 SP
- **Sprint Goal:** Hoàn thiện bộ máy gợi ý AI lõi: so khớp ngữ nghĩa 3 tầng, cache 277 vectors, xếp hạng đa tín hiệu 6 tiêu chí và pipeline batch SQL.
- **Review:** Hệ thống xếp hạng Top-K việc làm theo công thức 6 tiêu chí (30/25/25/10/5/5%), giảm mạnh truy vấn N+1 nhờ batch SQL và chạy offline-safe.
- **Retrospective:** Cache vector nhúng trong RAM và local_files_only=True giải quyết dứt điểm tình trạng chậm tải hoặc treo kết nối HuggingFace khi demo.

#### `SP5-01` — Xây dựng SkillMatcher lai 3 tầng (ai/skill_matcher.py) (`AI/ML` | 4 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/skill_matcher.py`)
- [x] Tầng 1: Exact Match (O(1) set intersection)
- [x] Tầng 2: Alias Expansion 2 chiều (126 aliases)
- [x] Tầng 3: Semantic Match (MiniLM-L12-v2, ngưỡng 0.75)

#### `SP5-02` — Cài đặt Embeddings Cache cho 277 kỹ năng (`AI/ML` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/embeddings_cache.py`)
- [x] Sinh sẵn models/skill_embeddings.npy & skill_names.json
- [x] Nạp cache 1 lần qua @lru_cache
- [x] Dùng local_files_only=True + fallback Exact/Alias

#### `SP5-03` — Cài đặt RankingEngine 6 tiêu chí (ai/ranking.py) (`AI/ML` | 4 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/ranking.py`)
- [x] Trọng số 30/25/25/10/5/5% đúng tài liệu thiết kế
- [x] Công thức recency exp(-days_old/30)
- [x] So khớp dải lương với user_preferences

#### `SP5-04` — Điều phối pipeline 9 bước & Batch SQL tránh N+1 (`AI/ML` | 4 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/recommender.py`)
- [x] Gom 1 truy vấn WHERE js.job_id IN (...) lấy job_skills
- [x] Tính market_demand theo batch cho Top-K việc làm
- [x] Fallback sang student_skills khi user chưa có CV

#### `SP5-05` — Lưu & cập nhật kết quả gợi ý vào bảng recommendations (`Database` | 2 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `database/recommendations`)
- [x] UNIQUE(user_id, job_id) tránh bản ghi trùng
- [x] Lưu match_score, skill_match, career_match, reason
- [x] Cập nhật timestamp khi người dùng chạy gợi ý lại

#### `SP5-06` — Xây dựng trang /cv/recommendations trực quan (`Frontend` | 3 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `app/templates/cv/recommendations.html`)
- [x] Hiển thị Match Score 0–100 và nhãn phù hợp
- [x] Hiển thị lý do gợi ý ngắn gọn tiếng Việt
- [x] Liên kết nhanh tới trang Skill Gap từng việc làm

#### `SP5-07` — Chạy thử 3 kịch bản chấm điểm chuẩn (60.90/81.65/24.20) (`QA/Docs` | 2 SP | Nguyễn Quang | Cột: **Done** | Đầu ra: `Bảng kiểm chứng điểm`)
- [x] Xác minh kịch bản Backend khá → 60.90/100
- [x] Xác minh kịch bản Backend giỏi → 81.65/100
- [x] Xác minh kịch bản chuyển ngành → 24.20/100

#### `SP5-08` — Viết kiểm thử gợi ý (tests/test_recommendation_fix.py) (`QA/Docs` | 2 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `tests/test_recommendation_fix.py`)
- [x] Kiểm tra job khớp xếp trên job lệch ngành
- [x] Kiểm tra fallback khi user chưa tải CV
- [x] Xác nhận không phát sinh lỗi khi DB ít job


### Sprint 6 (Tuần 11 – Tuần 12) — 23 SP
- **Sprint Goal:** Xây dựng Skill Gap v3 (chứng cứ ±50 chữ, log1p priority), Explainable AI tiếng Việt, lộ trình học 3 giai đoạn và Chatbot ngữ cảnh.
- **Review:** Sinh viên xem rõ mình thiếu kỹ năng nào, lý do từ AI bằng tiếng Việt, lộ trình học 3 giai đoạn miễn phí và trò chuyện với Chatbot phản hồi <10ms.
- **Retrospective:** Thêm bộ chuẩn hóa tiếng Việt không dấu giúp Chatbot hiểu chính xác câu hỏi gõ tắt như 'viet cv backend'.

#### `SP6-01` — Phân tích Skill Gap v3 (HAS / PARTIAL / MISSING) (`AI/ML` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/skill_gap.py`)
- [x] Tách kỹ năng required và preferred
- [x] Gán trạng thái 3 mức dựa trên SkillMatcher
- [x] Xử lý an toàn khi job chưa khai báo skills

#### `SP6-02` — Trích bằng chứng CV ±50 ký tự & nén log1p priority (`AI/ML` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/skill_gap.py`)
- [x] Hàm find_cv_evidence() cắt ±50 ký tự quanh skill
- [x] Công thức math.log1p(market_demand) * (1-prof) * rel
- [x] Áp dụng category_boost = 1.2 cho lõi ngành

#### `SP6-03` — Xây dựng Explainable AI tiếng Việt (ai/explanation.py) (`AI/ML` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/explanation.py`)
- [x] Trả JSON 5 khối: summary, alignment, reasons, gaps, actions
- [x] Diễn giải tiếng Việt tự nhiên cho sinh viên
- [x] Lưu summary vào cột recommendations.reason

#### `SP6-04` — Lộ trình học 3 giai đoạn & 43 tài nguyên miễn phí (`AI/ML` | 3 SP | Nguyễn Quang | Cột: **Done** | Đầu ra: `ai/learning_resources.py`)
- [x] Soạn RESOURCE_MAPPINGS cho 43 kỹ năng IT
- [x] Thêm 6 nguồn dự phòng GENERIC_RESOURCES
- [x] Sắp xếp prerequisites thành 3 pha 2/4/4 tuần

#### `SP6-05` — Chatbot tư vấn hướng nghiệp & chuẩn hóa không dấu (`AI/ML` | 4 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `ai/chatbot/engine.py`)
- [x] Soạn knowledge_base.json gồm 16 chủ đề
- [x] normalize_vietnamese() bỏ dấu chính xác
- [x] calculate_match_score() 1.0 / 0.5 / threshold 0.3

#### `SP6-06` — API Chatbot ngữ cảnh, Quick Reply Chips & lịch sử (`Backend` | 2 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `app/routes/chatbot.py`)
- [x] POST /api/chatbot đọc kỹ năng user để cá nhân hóa
- [x] Trả HTTP 401 thân thiện cho khách chưa đăng nhập
- [x] Lưu hội thoại vào bảng chat_history

#### `SP6-07` — Giao diện Skill Gap, biểu đồ & widget Chatbot nổi (`Frontend` | 3 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `app/templates/cv/gap_analysis.html`)
- [x] Hiển thị thanh trạng thái HAS/PARTIAL/MISSING
- [x] Hiển thị lộ trình học 3 giai đoạn & link miễn phí
- [x] Tích hợp widget chat & Dark Mode đồng bộ

#### `SP6-08` — Viết kiểm thử Skill Gap & Chatbot (tests/test_skill_gap.py) (`QA/Docs` | 2 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `tests/test_skill_gap.py`)
- [x] Kiểm tra thứ tự ưu tiên log1p × 1.2
- [x] Kiểm tra bằng chứng CV ±50 ký tự
- [x] Test câu hỏi không dấu 'viet cv backend'


### Sprint 7 (Tuần 13 – Tuần 14) — 22 SP
- **Sprint Goal:** Hoàn thiện phân hệ Admin, siết bảo mật OWASP (6 HTTP headers, CSV sanitization), sửa lỗi QA, deploy Render và bàn giao báo cáo/slide.
- **Review:** Đạt 111/111 pytest pass, 21/21 trang UI pass, sửa dứt điểm 4 lỗi QA nghiêm trọng, deploy trực tuyến trên Render và hoàn tất báo cáo ~100 trang + bảng Trello + slide.
- **Retrospective:** Việc giữ nhật ký QA và đồng bộ Trello xuyên suốt 14 tuần giúp hoàn thiện báo cáo và chuẩn bị bảo vệ nhanh, số liệu nhất quán 100%.

#### `SP7-01` — Admin Dashboard, quản lý Users & bảo vệ tài khoản self (`Backend` | 3 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `app/routes/admin.py`)
- [x] Xem danh sách, lọc và xem chi tiết hồ sơ/CV user
- [x] Đổi role Student ↔ Admin và xóa user
- [x] Chặn Admin tự hạ quyền hoặc tự xóa chính mình

#### `SP7-02` — Admin duyệt Applications modal, Analytics & Settings (`Frontend` | 3 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `app/templates/admin/`)
- [x] Modal xem chi tiết đơn ứng tuyển & đổi trạng thái
- [x] Biểu đồ cung–cầu kỹ năng trên /admin/analytics
- [x] Trang /admin/settings allowlisted, ẩn BREVO_API_KEY

#### `SP7-03` — Xuất 3 file CSV chống Formula Injection & Danger Zone (`Security` | 2 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `app/routes/admin.py`)
- [x] Hàm sanitize_csv_cell chặn =, +, -, @ đầu ô
- [x] Xuất users, jobs, applications
- [x] Danger Zone dọn chat_history & recommendations

#### `SP7-04` — Áp dụng 6 HTTP Security Headers & chống XSS (`Security` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `app/__init__.py`)
- [x] Thêm CSP, X-Frame-Options, X-Content-Type-Options
- [x] Thêm Referrer-Policy, Permissions-Policy, HSTS
- [x] Áp dụng sanitize_html & render_safe_markdown

#### `SP7-05` — Migration sửa schema (12 lệnh ALTER TABLE) & QA fixes (`Database` | 2 SP | Nguyễn Thạch Lê Hoàn | Cột: **Done** | Đầu ra: `scripts/migrate_schema_fixes.py`)
- [x] Bổ sung cột student_profiles (phone..updated_at)
- [x] Bổ sung jobs.updated_at & applications.updated_at
- [x] Khắc phục 4 lỗi QA phát hiện khi test UI

#### `SP7-06` — Chạy kiểm thử toàn diện pytest (111) & UI E2E (21 trang) (`QA/Docs` | 3 SP | Nguyễn Văn Phú Bình | Cột: **Done** | Đầu ra: `test_ui_comprehensive.py`)
- [x] Xác nhận 111 passed, 0 failed (pytest -v)
- [x] Xác nhận 21/21 màn hình web & Dark Mode ổn định
- [x] Lập bảng 16 kịch bản kiểm thử nghiệm thu

#### `SP7-07` — Triển khai production trên Render & cấu hình biến môi trường (`Backend` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `it-career-match.onrender.com`)
- [x] Cấu hình Gunicorn, PostgreSQL URL & Secret Key
- [x] Kiểm tra đăng nhập, AI gợi ý & Chatbot trên môi trường live
- [x] Kiểm tra HTTP headers thực tế

#### `SP7-08` — Hoàn thiện Báo cáo SIU đen trắng, bảng Trello & Slide AI (`QA/Docs` | 3 SP | Trần Quốc Huy | Cột: **Done** | Đầu ra: `docs/`)
- [x] Xuất báo cáo Word SIU đen trắng ~100 trang
- [x] Xuất Trello CSV 56 thẻ & hướng dẫn đồng bộ
- [x] Hoàn thiện Slide 16 trang & kịch bản thuyết trình
