# 🎯 IT Career Match

## Hệ thống gợi ý việc làm cá nhân hóa cho sinh viên IT tích hợp AI

**IT Career Match** là đồ án cuối kỳ môn **Một số vấn đề trong Công nghệ Phần mềm** (Khoa Kỹ thuật và Khoa học Máy tính, Trường Đại học Quốc tế Sài Gòn — SIU, HK1 năm học 2026–2027), do **Nhóm 4** thực hiện dưới sự hướng dẫn của **ThS. Nguyễn Thủy An**. Hệ thống kết hợp **Natural Language Processing (NLP)**, **Machine Learning**, **Multi-Signal Hybrid Ranking (TF-IDF + Semantic Embeddings)** và **Learning Resource Recommendation**.

---

## 🌐 Live Demo & Quản lý Dự án

- **Website:** https://it-career-match.onrender.com
- **Bảng Trello (Agile/Scrum — 7 Sprints / 14 tuần / 56 thẻ / 152 SP):** https://trello.com/b/1qpoYKdH
- **GitHub Repository:** https://github.com/Storqh/IT-Career-Match

> Website được triển khai trên Render Free nên lần truy cập đầu tiên có thể cần thời gian để server khởi động (cold start ~30-60s).

---

## ✨ Chức năng chính

### 🎓 Student (Sinh viên)

#### 🔐 Authentication & Bảo mật
- **Đăng ký / Đăng nhập / Đăng xuất** với password hashing **bcrypt** (tự động migrate các hash cũ sang `bcrypt` khi đăng nhập)
- **Xác thực OTP qua email** (OTP 6 số, hết hạn **10 phút**, giới hạn gửi lại 60s)
- **Quên mật khẩu / Đặt lại mật khẩu** qua liên kết email (Brevo API) kèm **HMAC-SHA256 password fingerprint** và chống dò tìm tài khoản (anti-enumeration)
- **Session-based authentication** với role-based authorization (`Student` / `Admin`), bảo vệ **CSRF token**, **Rate Limiting** (`InMemoryRateLimiter`) và đăng xuất an toàn qua `POST /logout`

#### 👤 Quản lý hồ sơ (Profile)
- Xem và cập nhật đầy đủ thông tin: Họ tên, Ngày sinh, Số điện thoại, Địa chỉ, Ngành học, Trường ĐH, Năm tốt nghiệp, GPA, LinkedIn, GitHub, Portfolio (kiểm tra URL hợp lệ `http`/`https`), Giới thiệu bản thân (`bio`)
- Quản lý danh sách kỹ năng cá nhân (multi-select từ bảng `skills`)
- Avatar tự động từ chữ cái đầu email và badge hiển thị vai trò (`Sinh viên` / `Admin`)

#### 📄 Phân tích CV (CV Analysis)
- **Upload CV**: Hỗ trợ PDF (`pdfplumber` / `pypdf`) và DOCX (`python-docx`), tối đa `5MB`, kéo-thả file, chuẩn hóa tên file an toàn (`safe_upload_filename`)
- **Nhập CV thủ công**: Dán nội dung CV trực tiếp để AI trích xuất kỹ năng (`parse_text.jinja`)
- **Trích xuất & so khớp kỹ năng**: Dictionary matching (**266 kỹ năng IT duy nhất / 277 mục gốc**, **126 biến thể viết tắt**) kết hợp Regex word-boundary và Semantic Embeddings (cache **277** vectors)
- **Lưu trữ nhiều CV**: Quản lý, xem chi tiết, tải hoặc xóa CV đã upload

#### 🤖 Dự đoán nghề nghiệp (Career Prediction)
- Phân loại CV thành **7 nhóm nghề**:
  - AI / Machine Learning
  - Backend Development
  - Cybersecurity
  - Data (Data Science / Analytics / Engineering)
  - DevOps / Cloud
  - Network / System
  - Other IT
- Model: **Logistic Regression + TF-IDF** (2000 features, n-gram 1-2)
- Accuracy: **83.64%** (46/55 test samples)

#### 🎯 Gợi ý việc làm (Job Recommendation)
- **Multi-Signal Ranking Engine** (`ai/ranking.py`) kết hợp nhiều tín hiệu:
  - **TF-IDF Cosine Similarity** (`30%`)
  - **Exact Skill Jaccard** (`25%`)
  - **Semantic Skill Matching** (`25%` — Sentence Transformers `paraphrase-multilingual-MiniLM-L12-v2`)
  - **Career Category Match** (`10%`)
  - **Recency** (`5%`) & **Salary Match** (`5%`)
- Hiển thị chi tiết:
  - Top-K việc làm phù hợp (`RECOMMENDATIONS_TOP_K`, mặc định `5`)
  - Match Score (0–100%)
  - **Matched Skills** (kỹ năng đã có) & **Missing Skills** (kỹ năng còn thiếu)
  - **Skill Gap Analysis** với phân tích chi tiết
  - **Recommendation Explanation** (tóm tắt lý do gợi ý)

#### 📚 Tài nguyên học tập (Learning Resources)
- Gợi ý **khóa học/tài liệu miễn phí** cho từng kỹ năng còn thiếu:
  - freeCodeCamp, Coursera (audit), YouTube, Official Docs, GitHub
  - Hỗ trợ tiếng Anh & tiếng Việt
  - Đã biên soạn tài nguyên học tập cho **43 kỹ năng IT phổ biến** kèm **6 nguồn tài nguyên dự phòng** (`GENERIC_RESOURCES`)
- **Learning Path** (Lộ trình học) tự động theo thứ tự tiên quyết:
  - Phase 1: Cơ bản (Prerequisites)
  - Phase 2: Core Skills
  - Phase 3: Advanced / Integration
  - Ước lượng thời gian (tuần) cho từng phase

#### 💬 Chatbot Tư vấn (IT Career Assistant)
- Floating widget góc phải dưới, lưu lịch sử hội thoại theo người dùng (`chat_history`)
- Trợ lý rule-based dựa trên knowledge base (`ai/chatbot/knowledge_base.json`): tìm hiểu nhóm nghề IT, kỹ năng cần thiết, lộ trình học tập
- **Quick Reply Chips**: Viết CV IT, Học Backend, Học AI/ML, Phỏng vấn IT...
- Render markdown `**bold**` và xuống dòng an toàn qua DOM (chống XSS), hiển thị thông báo mời đăng nhập thân thiện khi chưa đăng nhập (`401`)
- Nội dung chỉ mang tính tham khảo

#### 🔍 Tìm kiếm việc làm (Job Search)
- Tìm kiếm từ khóa (`title`, `company`, `skills`, `description`)
- **Bộ lọc nâng cao**: Nhóm nghề, Địa điểm, Loại hình (`Full-time` / `Part-time` / `Intern` / `Remote`), Cấp bậc, Mức lương
- Sắp xếp: Mới nhất, Match Score, Lương
- Phân trang (`JOBS_PER_PAGE = 9`), lưu việc làm yêu thích (`Favourites`)

#### 📋 Đơn ứng tuyển (Applications)
- Nộp đơn với CV đã upload
- Theo dõi trạng thái: `Pending` / `Accepted` / `Rejected` / `Withdrawn`
- Xem chi tiết đơn ứng tuyển

---

### 🛡️ Admin Management

#### 📊 Dashboard Admin
- **Thống kê tổng quan**: Users, Jobs, Applications, New Users (7 ngày)
- Thao tác nhanh: Đăng tin, Quản lý users, Duyệt đơn, Báo cáo, Xuất CSV

#### 👥 Quản lý Users
- Danh sách có tìm kiếm, lọc theo Role (`Student` / `Admin`) và Status (`Verified` / `Unverified`), phân trang
- Xem chi tiết user (`/admin/users/<id>`): Profile, Skills, CVs
- **Đổi Role** `Student ↔ Admin` (chặn Admin tự hạ quyền chính mình)
- **Xóa user** (có xác nhận, chặn Admin tự xóa chính mình, bảo vệ dữ liệu liên quan)

#### 💼 Quản lý Tin tuyển dụng (Jobs)
- CRUD đầy đủ: Tạo, Sửa, Xem, Xóa, Toggle Active/Inactive (`/jobs/admin*`)
- Form kỹ năng: Checkbox multi-select đã loại trùng lặp từ bảng `skills`
- Lọc: Active / Inactive / All

#### 📝 Quản lý Đơn ứng tuyển
- Lọc theo trạng thái, phân trang
- Xem chi tiết đơn qua modal (`GET /admin/applications/<id>`): thông tin CV, kỹ năng và job ứng tuyển
- Cập nhật trạng thái (`Pending` / `Accepted` / `Rejected` / `Withdrawn`)

#### 📈 Báo cáo & Phân tích (Analytics)
- Thống kê Jobs theo Category / Location / Level / Job Type
- Thống kê Applications theo Status / Month
- Top Skills được yêu cầu vs nguồn cung kỹ năng từ sinh viên

#### ⚙️ Cài đặt hệ thống (Settings)
- **Email (Brevo)**: `BREVO_API_KEY` (ẩn giá trị khi GET để bảo mật), `BREVO_SENDER_EMAIL`, `BREVO_SENDER_NAME`
- **Hệ thống & AI/ML (allowlisted keys)**: `SITE_NAME`, `SITE_DESCRIPTION`, `JOBS_PER_PAGE`, `RECOMMENDATIONS_TOP_K`, `MAX_FILE_SIZE_MB`, `ENABLE_RECOMMENDATIONS`, `ENABLE_CHATBOT`, `ENABLE_SKILL_GAP`
- Lưu vào database (`settings`), áp dụng ngay không cần restart
- **Danger Zone**: Xóa cache recommendations (`POST /admin/danger/clear-recommendations`) hoặc lịch sử chatbot (`POST /admin/danger/clear-chat-history`)

#### 📤 Xuất dữ liệu (Export)
- **CSV riêng biệt** với bảo vệ chống CSV Formula Injection (`sanitize_csv_cell`):
  - Users (`/admin/export/users`)
  - Jobs (`/admin/export/jobs`)
  - Applications (`/admin/export/applications`)
- **Bảo mật**: Không xuất password hoặc password hash

---

## 🧠 Machine Learning

### Dataset
Dataset ban đầu 289 samples. Sau xử lý: **275 samples, 7 classes**.

| Career Category | Samples |
|---|---:|
| Other IT | 99 |
| DevOps / Cloud | 49 |
| Network / System | 36 |
| Data | 35 |
| Backend | 22 |
| Cybersecurity | 19 |
| AI / ML | 15 |
| **Total** | **275** |

### Pipeline
```text
Career Dataset
      ↓
Text Preprocessing (lowercase, remove special chars, tokenize)
      ↓
TF-IDF Vectorization (max_features=2000, ngram_range=(1,2))
      ↓
Train / Test Split (80/20)
      ↓
Logistic Regression (class_weight=balanced, max_iter=1000)
      ↓
Career Classification
      ↓
Model Evaluation
```

### Model Performance
| Metric | Score |
|---|---:|
| Accuracy | 83.64% |
| Precision (Weighted) | 83.94% |
| Recall (Weighted) | 83.64% |
| F1-Score (Weighted) | 83.43% |

---

## 🎯 Recommendation Algorithm

```text
Student CV / Profile Skills
    ↓
Extract & Normalize Skills (Dictionary + Preprocessing)
    ↓
Career Prediction (TF-IDF + Logistic Regression)
    ↓
Load Active Jobs from PostgreSQL
    ↓
Multi-Signal Scoring (ai/ranking.py):
  • TF-IDF Cosine Similarity     (0.30)
  • Exact Skill Jaccard          (0.25)
  • Semantic Skill Similarity    (0.25 - paraphrase-multilingual-MiniLM-L12-v2)
  • Career Category Match        (0.10)
  • Recency                      (0.05)
  • Salary Match                 (0.05)
    ↓
Job Ranking → Top-K + Skill Gap & Learning Path
```

### Skill Gap Analysis
- **Matched Skills**: Kỹ năng sinh viên đã có khớp yêu cầu việc làm
- **Missing Skills**: Kỹ năng yêu cầu mà sinh viên chưa có
- **Recommendation Explanation**: Tóm tắt lý do gợi ý (Career match, Skill match %, Similarity)

### Learning Resources Integration
- Mỗi Missing Skill → Gợi ý 3-5 tài nguyên học miễn phí
- **Learning Path**: Tự động sắp xếp theo prerequisite dependencies
  - Ví dụ: React → cần JavaScript + HTML/CSS trước
  - Docker → cần Linux cơ bản
  - Kubernetes → cần Docker + Linux

---

## 🏗️ System Architecture

```text
Web Browser (HTML5 / CSS3 / Bootstrap 5.3 / Dark Mode / Vanilla JS ES6 / Jinja2)
                         |
                         v
      Flask Backend (Blueprints + CSRF / Security Headers / Rate Limiter)
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
      PostgreSQL    CV Processing    AI / ML Module
    (psycopg3 +     (pdfplumber /    TF-IDF + Logistic Regression
     psycopg_pool)   pypdf / docx)   Sentence Transformers + FAISS
                                        |
                                        v
                               Multi-Signal Ranking Engine
                               Skill Gap & Explanation
```

---

## 🗄️ Database (PostgreSQL)

**Các bảng chính:**
```text
users                 - Tài khoản (user_id, email, password_hash, role, is_verified, otp_code, ...)
student_profiles      - Hồ sơ (profile_id, user_id, full_name, date_of_birth, major, bio, avatar,
                               phone, address, university, graduation_year, gpa,
                               linkedin, github, portfolio, created_at, updated_at)
cvs                   - CV đã upload/nhập (cv_id, user_id, filename, filepath, extracted_text, extracted_skills, ...)
skills                - Danh mục kỹ năng (skill_id, skill_name, category)
student_skills        - Kỹ năng của sinh viên (user_id, skill_id, proficiency)
jobs                  - Tin tuyển dụng (job_id, title, company, location, category, level, salary, ..., updated_at)
job_skills            - Kỹ năng yêu cầu việc làm (job_id, skill_id, is_required)
recommendations       - Kết quả gợi ý (user_id, job_id, match_score, skill_match, career_match, matched_skills, missing_skills, explanation)
favourites            - Việc làm yêu thích (user_id, job_id)
applications          - Đơn ứng tuyển (user_id, job_id, cv_id, status, applied_at, updated_at)
chat_history          - Lịch sử hội thoại chatbot theo user
user_preferences      - Tùy chọn cá nhân của người dùng
settings              - Cài đặt hệ thống lưu trong database
```

---

## 🎨 UI/UX & Frontend Features

### Sidebar & App Shell
- **3-Zone Layout**: Sidebar (fixed) + Header (sticky) + Main Content
- **Collapse/Expand**: Toggle button với smooth transition (`260px ↔ 72px`)
- **State Persistence**: `localStorage`, default EXPANDED, anti-flicker script
- **Dark Mode**: Nút chuyển giao diện sáng/tối (`[data-theme-toggle]`), lưu `icm-theme` vào `localStorage` và áp dụng `[data-theme="dark"]` không giật nháy khi tải trang
- **Custom Scrollbar & No Horizontal Scroll**: `overflow-x: hidden` trên sidebar & nav
- **Responsive**: Mobile drawer (`<992px`) kèm backdrop overlay

### Chatbot Widget
- Floating button (bottom-right), animated open/close
- **Header**: Flex layout (Avatar + Title bên trái | Close bên phải), online status dot
- **Messages**: Chat bubbles bo góc (`16px`), tự động phân tích markdown an toàn (chống XSS)
- **Quick Reply Chips**: `flex-wrap: wrap`, pill shape (`9999px`), không bị cắt mép

### Alert System & Security UX
- Standardized Bootstrap 5 alerts với **inline SVG close button (`16px`)**
- Auto-inject `X-CSRFToken` trong `static/js/pro-ui.js` cho các `fetch` requests cùng origin
- Trang lỗi tùy chỉnh thân thiện (`403`, `404`, `500`)

### Dashboard Cards
- Student Dashboard: bố cục 3 cột (Profile, Skills, CV) với `.card.h-100`
- Flash messages hiển thị gọn ở đầu vùng nội dung chính

---

## 🐳 Docker & Docker Compose (PostgreSQL)

File `docker-compose.yml` cung cấp container **PostgreSQL 16** (`postgres:16`, container `it-career-match-db`, database `it_career_match`, port host **`5433`** → container `5432`) phục vụ phát triển và kiểm thử cục bộ.

### Requirements
- Git
- Docker Desktop (Engine đang chạy)
- Docker Compose (built-in)

### Khởi chạy PostgreSQL với Docker Compose

**1. Clone repository**
```bash
git clone https://github.com/Storqh/IT-Career-Match.git
cd IT-Career-Match
```

**2. Tạo file môi trường**
```powershell
# Windows PowerShell
Copy-Item .env.example .env
```
```bash
# macOS / Linux
cp .env.example .env
```
Cập nhật `.env` với thông số PostgreSQL (`postgresql://postgres:<password>@localhost:5433/it_career_match`), `SECRET_KEY`, và `BREVO_API_KEY` (tùy chọn khi phát triển local).

**3. Khởi chạy PostgreSQL container**
```bash
docker compose up -d
```

**4. Kiểm tra & Logs**
```bash
docker compose ps
docker compose logs -f postgres
```

**5. Áp dụng schema fixes (nếu DB vừa khởi tạo)**
```bash
python scripts/migrate_schema_fixes.py
```

**6. Chạy Flask app local**
```bash
python app.py
```
Truy cập ứng dụng tại: `http://127.0.0.1:5000` (port có thể cấu hình qua biến môi trường `PORT`, mặc định `debug=False` và bật debug bằng `FLASK_DEBUG=1`).

### Docker Commands Cheatsheet
```bash
# Khởi động PostgreSQL
docker compose up -d

# Kiểm tra container
docker compose ps

# Xem log real-time
docker compose logs -f

# Dừng (giữ volume data)
docker compose down

# Dừng VÀ xóa volume (MẤT DATA DATABASE)
docker compose down -v
```

> ⚠️ **Lưu ý data**: PostgreSQL dùng Docker volume `postgres_data`. `docker compose down` không xóa volume. Chỉ dùng `docker compose down -v` khi chắc chắn muốn reset database.

---

## 📁 Project Structure

```text
IT-Career-Match/
├── app.py                      # Entry point (PORT, FLASK_DEBUG)
├── config.py                   # App Config (Development / Production / Testing)
├── docker-compose.yml          # PostgreSQL 16 service (port 5433)
├── requirements.txt
├── README.md
├── AI_MODULES.md
├── DEVELOPMENT.md
├── test_ui_comprehensive.py    # Script kiểm thử UI/routes toàn diện
├── .env.example
├── .gitignore
├── ai/                         # AI/ML & Chatbot Modules
│   ├── __init__.py
│   ├── career_classifier.py    # Logistic Regression + TF-IDF
│   ├── cv_parser.py            # PDF/DOCX text extraction
│   ├── embeddings_cache.py     # Skill embeddings cache
│   ├── explanation.py          # Recommendation explanations
│   ├── learning_resources.py   # Learning resource & path recommender
│   ├── match_score.py          # Match score calculator
│   ├── ranking.py              # Multi-signal ranking engine
│   ├── recommender.py          # Main recommendation engine
│   ├── skill_extractor.py      # Skill extraction from text
│   ├── skill_gap.py            # Skill gap analysis
│   ├── skill_matcher.py        # Hybrid semantic skill matching
│   ├── text_preprocessing.py   # Text cleaning, tokenization
│   └── chatbot/
│       ├── __init__.py
│       ├── engine.py           # Rule-based chatbot engine
│       └── knowledge_base.json # IT career Q&A knowledge base
├── app/
│   ├── __init__.py             # Flask app factory, headers, CSRF, filters
│   └── routes/                 # Flask Blueprints
│       ├── __init__.py
│       ├── admin.py            # Admin routes
│       ├── auth.py             # Auth routes
│       ├── chatbot.py          # Chatbot API
│       ├── cv.py               # CV routes
│       ├── jobs.py             # Job search & admin job CRUD routes
│       └── profile.py          # Profile routes
├── database/
│   ├── __init__.py
│   ├── connection_pool.py      # psycopg3 + psycopg_pool connection pool
│   └── database.py             # Database queries & helpers
├── data/
│   ├── career_dataset.csv
│   ├── career_ml_dataset.csv
│   ├── career_preprocessed.csv
│   ├── jobs.csv
│   └── seed_jobs.py
├── models/
│   ├── career_classifier.joblib
│   ├── tfidf_vectorizer.joblib
│   ├── skill_embeddings.npy
│   └── skill_names.json
├── scripts/
│   ├── migrate_schema.py
│   ├── migrate_schema_fixes.py # Schema migration for profiles/jobs/applications
│   └── rotate_secrets.py
├── utils/
│   ├── email_utils.py          # Brevo email & OTP sender
│   ├── file_utils.py           # File upload handling
│   └── security.py             # CSRF, rate limiter, HTML/CSV sanitization, URL/token checks
├── static/
│   ├── css/
│   │   ├── pro-ui.css          # Main design system + Dark Mode
│   │   └── chatbot.css         # Chatbot widget styles
│   └── js/
│       ├── pro-ui.js           # Sidebar, theme toggle, CSRF fetch helper
│       ├── auth.js
│       └── chatbot.js          # Safe DOM chatbot UI
├── templates/
│   ├── base.jinja
│   ├── index.jinja             # Landing page
│   ├── layouts/
│   │   ├── auth.jinja          # Auth pages layout
│   │   ├── dashboard.jinja     # Dashboard layout (3-zone)
│   │   └── public.jinja        # Public pages layout
│   ├── components/
│   │   ├── app_header.jinja    # Top header + theme toggle
│   │   ├── app_sidebar.jinja   # Sidebar nav
│   │   ├── chatbot.jinja       # Chatbot widget
│   │   ├── page_header.jinja
│   │   └── ui_macros.jinja     # Jinja2 macros
│   ├── admin/                  # Admin templates
│   │   ├── dashboard.jinja
│   │   ├── users.jinja
│   │   ├── user_detail.jinja
│   │   ├── jobs.jinja
│   │   ├── job_form.jinja
│   │   ├── applications.jinja
│   │   ├── analytics.jinja
│   │   └── settings.jinja
│   ├── dashboard.jinja         # Student dashboard
│   ├── edit_profile.jinja
│   ├── upload_cv.jinja
│   ├── parse_text.jinja        # Manual CV input
│   ├── my_cvs.jinja
│   ├── view_cv.jinja
│   ├── recommendations.jinja   # Job recommendations
│   ├── gap_analysis.jinja      # Skill gap detail
│   ├── jobs.jinja
│   ├── job_detail.jinja
│   ├── my_favourites.jinja
│   ├── my_applications.jinja
│   ├── login.jinja
│   ├── register.jinja
│   ├── forgot_password.jinja
│   ├── reset_password.jinja
│   ├── verify_otp.jinja
│   └── errors/
│       ├── 403.jinja
│       ├── 404.jinja
│       └── 500.jinja
├── uploads/                    # CV uploads (gitignored)
└── tests/
    ├── conftest.py
    ├── test_career_classifier.py
    ├── test_cv_upload.py
    ├── test_qa_fixes.py
    ├── test_recommendation_fix.py
    ├── test_skill_extractor.py
    └── test_skill_gap.py
```

---

## 🛠️ Technologies

| Category | Stack |
|---|---|
| **Backend** | Python 3.10+, Flask 3+, PostgreSQL 16, psycopg3, psycopg-pool, Gunicorn |
| **Machine Learning & NLP** | scikit-learn, sentence-transformers (`paraphrase-multilingual-MiniLM-L12-v2`), faiss-cpu, pandas, NumPy, TF-IDF, Logistic Regression, Cosine Similarity, joblib |
| **CV Processing** | pdfplumber, pypdf, python-docx |
| **Security** | bcrypt, CSRF Protection (`csrf_token` / `X-CSRFToken`), `InMemoryRateLimiter`, HTML/Markdown & CSV sanitization |
| **Frontend** | HTML5, CSS3 (Custom Properties + Dark Mode), Bootstrap 5.3, Bootstrap Icons, Vanilla JS ES6, Jinja2 |
| **Email & Export** | Brevo (Sendinblue) API (`sib-api-v3-sdk`), csv, openpyxl |
| **Testing & DevOps** | pytest, Git, GitHub, Docker Compose, Render |

---

## 🚀 Run Locally Without Docker

### Prerequisites
- Python 3.10+
- PostgreSQL 14+ (hoặc chạy PostgreSQL 16 qua `docker compose up -d`)

### Steps
```bash
# 1. Clone
git clone https://github.com/Storqh/IT-Career-Match.git
cd IT-Career-Match

# 2. Virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 3. Dependencies
pip install -r requirements.txt

# 4. Environment (.env)
# Tham khảo .env.example, điền:
# SECRET_KEY, DATABASE_URL, BREVO_API_KEY, v.v.
# Tạo secret key:
python -c "import secrets; print(secrets.token_hex(32))"

# 5. Schema migration (khi khởi tạo DB lần đầu)
python scripts/migrate_schema_fixes.py

# 6. Run (PORT mặc định 5000, debug=False mặc định; thêm FLASK_DEBUG=1 khi cần debug)
python app.py
```
Mở: `http://127.0.0.1:5000`

---

## 🧪 Testing & QA Verification

Dự án đi kèm bộ test tự động bằng `pytest` (kiểm thử unit, tích hợp route, bảo mật và AI/ML) và script kiểm thử UI/routes toàn diện:

```bash
# Chạy toàn bộ unit & integration tests
.venv\Scripts\python.exe -m pytest -v

# Chạy kiểm thử toàn diện UI & HTTP routes (khi server hoặc app context sẵn sàng)
.venv\Scripts\python.exe test_ui_comprehensive.py
```

Kết quả kiểm thử sau đợt QA & Security Hardening gần nhất:
- `pytest -v`: **111 passed, 0 failed** (1 warning).
- `test_ui_comprehensive.py`: **21/21 pages passed**, **0 errors / 0 critical issues**.

---

## 🔒 Security

- ✅ **Password hashing với `bcrypt`** (tự động nâng cấp hash cũ khi người dùng đăng nhập)
- ✅ **CSRF Protection** toàn cục (`csrf_token` trong form và `X-CSRFToken` trong `fetch` headers)
- ✅ **HTTP Security Headers** (`Content-Security-Policy`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, `Strict-Transport-Security`)
- ✅ **Rate Limiting** (`InMemoryRateLimiter`) cho các luồng nhạy cảm (đăng nhập, đăng ký, OTP, quên mật khẩu, chatbot)
- ✅ **Session-based authentication** với role-based authorization (`Student` / `Admin`), `@admin_required`, và đăng xuất qua `POST /logout`
- ✅ **OTP & Password Reset an toàn**: OTP 6 số hết hạn **10 phút**, cooldown gửi lại 60s; token reset dùng **HMAC-SHA256 `password_fingerprint`** (không nhúng `password_hash`) và không tiết lộ sự tồn tại của email
- ✅ **Input & Output Sanitization**: `sanitize_html`, `render_safe_markdown`, kiểm tra URL `http`/`https` (`is_safe_http_url`), chống CSV Formula Injection (`sanitize_csv_cell`) khi Admin export
- ✅ **File validation**: Kiểm tra định dạng (`PDF`/`DOCX`), giới hạn dung lượng (`5MB`), chuẩn hóa tên file an toàn (`safe_upload_filename`)
- ✅ **SQL Parameterized Queries** với `psycopg3` và connection pool (`psycopg_pool`)
- ✅ **Custom Error Pages** (`403`, `404`, `500`) không rò rỉ stack trace cho người dùng cuối

---

## ⚠️ Current Limitations

- Dataset ML phân loại nghề còn nhỏ (275 samples), một số class ít data (`AI/ML`: 15, `Cybersecurity`: 19)
- Skill Extraction vẫn dựa nhiều vào từ điển kỹ năng (chưa dùng NER/Transformer chuyên biệt)
- Chưa có Collaborative Filtering dựa trên hành vi nhiều người dùng thực tế
- Render Free tier: Cold start ~30-60s, sleep sau 15 phút idle
- Cần persistent storage bên ngoài cho file CV uploads khi deploy multi-instance
- Chưa thiết lập CI/CD pipeline tự động (GitHub Actions)

---

## 🔮 Future Development

- [ ] REST API cho frontend SPA / mobile
- [x] Semantic Embeddings (Sentence Transformers `paraphrase-multilingual-MiniLM-L12-v2`)
- [ ] Transformer-based NLP / NER cho skill extraction
- [ ] Collaborative Filtering + Hybrid Recommendation nâng cao
- [ ] Job API Integration (LinkedIn, VietnamWorks, TopCV...)
- [ ] CV Scoring & ATS Optimization
- [ ] Learning Path Recommendation nâng cao & cá nhân hóa theo tiến độ
- [ ] Advanced Admin Analytics (interactive charts, cohorts)
- [ ] Cloud File Storage (AWS S3, Cloudinary)
- [x] Automated Testing (`pytest` — 111 tests)
- [ ] CI/CD Pipeline (GitHub Actions)
- [ ] Chatbot RAG (truy xuất real-time jobs/skills từ DB)

---

## 🎓 Project Purpose

Dự án được xây dựng nhằm nghiên cứu và áp dụng:
- **Machine Learning** (Classification, Similarity, Recommendation)
- **Natural Language Processing** (Text preprocessing, TF-IDF, Skill extraction)
- **Recommendation Systems** (Content-based, Skill Gap, Explanation)
- **Web Development** (Flask, Jinja2, Bootstrap, Modern CSS/JS)
- **Database Design** (PostgreSQL, Relational schema, Migrations)
- **Software Engineering** (Clean architecture, Blueprints, Modular AI)
- **Scrum & Deployment** (Docker, Render, Git workflow)

> **Gợi ý việc làm cá nhân hóa cho sinh viên Công nghệ Thông tin dựa trên CV, kỹ năng và Machine Learning.**

---

## 📦 Tài liệu & Báo cáo đính kèm (`docs/`)

| Tệp tài liệu | Nội dung |
| :--- | :--- |
| [Bao_Cao_Do_An_IT_Career_Match.docx](docs/Bao_Cao_Do_An_IT_Career_Match.docx) | Báo cáo đồ án cuối kỳ (6 chương, 4 phụ lục, 91 bảng, 10 sơ đồ, đồng bộ 14 tuần / 7 Sprints) |
| [Trello_Board_IT_Career_Match_14Tuan.csv](docs/Trello_Board_IT_Career_Match_14Tuan.csv) | Dữ liệu 56 thẻ Trello (`SP1-01` → `SP7-08`, 152 SP) chuẩn Blue Cat Importer |
| [Huong_Dan_Tao_Bang_Trello_Khop_Bao_Cao.md](docs/Huong_Dan_Tao_Bang_Trello_Khop_Bao_Cao.md) | Hướng dẫn tạo và vận hành bảng Trello 5 cột, 6 nhãn |
| [Thuyet_Trinh_AI_IT_Career_Match_v2.pptx](docs/Thuyet_Trinh_AI_IT_Career_Match_v2.pptx) | Slide thuyết trình các chức năng AI (16 slides kèm Speaker Notes) |
| [Tai_Lieu_Hieu_Va_Kich_Ban_Thuyet_Trinh_AI.md](docs/Tai_Lieu_Hieu_Va_Kich_Ban_Thuyet_Trinh_AI.md) | Sổ tay đọc hiểu thuật toán, lý do chọn và kịch bản thuyết trình chi tiết |

---

## 👨‍💻 Author & Phân công Nhóm 4 (152 SP)

- **Giảng viên hướng dẫn:** ThS. Nguyễn Thủy An
- **Trần Quốc Huy** (84802503708 — 25DPM) — Scrum Master / AI & Security Lead (**73 SP**)
- **Nguyễn Thạch Lê Hoàn** (84802503706 — 25DPM) — Backend & Database Developer (**34 SP**)
- **Nguyễn Văn Phú Bình** — Frontend & QA Engineer (**31 SP**)
- **Nguyễn Quang** (84802504185 — 25DPM) — Business Analyst / Data & Docs (**14 SP**)

GitHub: [Storqh/IT-Career-Match](https://github.com/Storqh/IT-Career-Match) | Trello: [Board công khai](https://trello.com/b/1qpoYKdH)

**IT Career Match — Hệ thống gợi ý việc làm cá nhân hóa cho sinh viên IT tích hợp AI**

---

## 📄 License

Dự án được xây dựng phục vụ mục đích học tập và nghiên cứu.
