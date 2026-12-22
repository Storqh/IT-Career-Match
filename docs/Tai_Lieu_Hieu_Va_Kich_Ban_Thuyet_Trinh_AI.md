# 📘 Sổ Tay Nhắc Ý Thuyết Trình, Lý Do Chọn Thuật Toán & Tra Cứu Code — IT Career Match

> Dùng kèm với file PowerPoint [Thuyet_Trinh_AI_IT_Career_Match_v2.pptx](Thuyet_Trinh_AI_IT_Career_Match_v2.pptx) (`16` slides).
> Khi chiếu, bấm `Alt + F5` (Presenter View) để xem sẵn ghi chú nói trên từng slide. Đọc file này là nắm trọn **chọn thuật toán gì, tại sao chọn, con số từ đâu ra, ưu nhược điểm và mở code ở dòng nào**.

---

## Phần 1: Nhớ Toàn Bộ 8 Module AI trong 1 Phút

| # | Module | Làm nhiệm vụ gì? | Cách làm & Con số cốt lõi | Mở code & dòng |
|---|---|---|---|---|
| **1** | **Đọc CV & Nhặt kỹ năng** | Rút chữ từ PDF/Word và bóc tên kỹ năng | Giữ `+ # .` (`C++`, `C#`, `.NET`); Bắt trọn từ (`\b`) chống dính `JavaScript`→`Java`; **`266`** skills + **`126`** viết tắt | [cv_parser.py](../ai/cv_parser.py) (`L4–L27`)<br>[text_preprocessing.py](../ai/text_preprocessing.py) (`L4–L41`)<br>[skill_extractor.py](../ai/skill_extractor.py) (`L7`, `L322`, `L480`, `L515`) |
| **2** | **Đoán 7 nhóm nghề** | Phân loại CV vào **7 nhóm nghề IT** | TF-IDF (`2000`, `1-2 gram`) + Hồi quy Logistic `balanced` trên **`275`** CV (`80/20`) → **`83.64%`**; ngưỡng `0.6` | [career_classifier.py](../ai/career_classifier.py) (`L46`, `L57–L60`, `L176–L250`, `L252`) |
| **3** | **So khớp 3 cấp độ** | Khớp cả kỹ năng đồng nghĩa/gần nghĩa | Cấp 1 Trùng y hệt → Cấp 2 Viết tắt (`126`) → Cấp 3 Gần nghĩa `MiniLM` (`≥ 0.75`); cache **`277`** kỹ năng | [skill_matcher.py](../ai/skill_matcher.py) (`L17–L56`, `L141`, `L158`)<br>[embeddings_cache.py](../ai/embeddings_cache.py) (`L18`, `L57`, `L132`) |
| **4** | **Chấm điểm 6 tiêu chí** | Xếp hạng Job thang **`0–100`** | `30%` Nội dung + `25%` Trùng y hệt + `25%` Gần nghĩa + `10%` Ngành + `5%` Tin mới (`30` ngày) + `5%` Lương | [ranking.py](../ai/ranking.py) (`L16–L38`, `L84–L192`)<br>[recommender.py](../ai/recommender.py) (`L283–L440`) |
| **5** | **Tìm phần thiếu & Ưu tiên** | Chỉ rõ thiếu gì & nên học gì trước | `HAS / PARTIAL / MISSING`; trích CV `±50` chữ; `Ưu tiên = log1p(số job) × thưởng 1.2` | [skill_gap.py](../ai/skill_gap.py) (`L16`, `L108–L167`, `L231`, `L340`) |
| **6** | **Tự giải thích tiếng Việt** | Tránh hộp đen, nói rõ vì sao hợp | Tạo 5 mục: Mức phù hợp (`≥80%` / `≥60%`), Hợp ngành, Điểm mạnh, Phần thiếu (+ số job), Hành động | [explanation.py](../ai/explanation.py) (`L11–L181`, `L184`) |
| **7** | **Lộ trình 3 giai đoạn** | Gợi ý link học miễn phí & thứ tự học | **`43`** kỹ năng có link miễn phí + `6` dự phòng; xếp theo môn tiên quyết → **3 Phase (`2 + 4 + 4` tuần)** | [learning_resources.py](../ai/learning_resources.py) (`L27`, `L205`, `L314–L407`) |
| **8** | **Chatbot hỏi đáp** | Hỏi đáp hướng nghiệp `<10ms` | **`16`** chủ đề JSON; bỏ dấu tiếng Việt; chấm `1.0 / 0.5` (`≥0.3`); đọc skill từ Profile + CV user | [engine.py](../ai/chatbot/engine.py) (`L51`, `L124`, `L175`, `L227`)<br>[chatbot.py](../app/routes/chatbot.py) (`L22–L65`) |

---

## Phần 2: Chọn Thuật Toán Gì? Tại Sao Chọn? Số Ở Đâu Ra? Ưu & Nhược?

> Phần này trả lời trực diện 4 câu hỏi quan trọng nhất khi bảo vệ đồ án.

### 2.1 Bảng giải mã 6 Thuật toán cốt lõi

| Thuật toán (Tên kỹ thuật) | Tại sao chọn thay vì cách khác? | Ưu điểm | Nhược điểm |
|---|---|---|---|
| **1. Bắt trọn từ + Từ điển** *(Pre-compiled Regex `\b` + `SKILL_ALIASES`)* | Chạy cực nhanh không cần gọi LLM; kiểm soát chính xác ranh giới từ để `JavaScript` không dính `Java`, `MySQL` không tách `SQL`. | • Chính xác cao với tên đã có<br>• Tốc độ `<1ms`, 0đ chi phí<br>• Dễ kiểm thử từng trường hợp | • Phụ thuộc bộ từ điển: công nghệ mới tinh ngoài `266` skill phải cập nhật thêm. |
| **2. Chấm từ đắt giá + Hồi quy Logistic** *(`TfidfVectorizer` + `LogisticRegression(class_weight="balanced")`)* | Dữ liệu chỉ có **`275`** CV mẫu — nếu dùng mạng sâu (BERT/Deep Learning) rất dễ học vẹt (*overfit*) và nặng RAM khi deploy server miễn phí. `balanced` giúp ngành ít CV (`AI/ML` 15, `Bảo mật` 19) không bị ngành đông (`Other IT` 99) đè bẹp. | • Nhẹ vài MB, suy luận vài ms<br>• Ít học vẹt trên tập nhỏ<br>• Đạt **`83.64%`** (46/55) trên test độc lập | • Kém đi khi CV viết quá ngắn, sai chính tả nhiều hoặc dùng từ hoàn toàn mới chưa từng gặp khi học. |
| **3. Biến kỹ năng thành số để đo gần nghĩa** *(Sentence Transformer `paraphrase-multilingual-MiniLM-L12-v2`)* | Nếu chỉ so chữ giống nhau, ứng viên biết `PyTorch` nộp vào việc cần `TensorFlow` sẽ bị 0 điểm. Chọn `MiniLM-L12-v2` vì nhẹ hơn các model lớn và hiểu được cả tiếng Anh lẫn tiếng Việt. | • Không chấm 0 oan cho kỹ năng cùng họ<br>• Đã tính sẵn `277` vector vào `.npy` nên tra tức thì | • Nặng bộ nhớ hơn so chữ thường (~50MB RAM cache) nếu gặp nhiều từ lạ chưa có sẵn trong file cache. |
| **4. Tổng hợp tuyến tính 6 tiêu chí** *(`RankingEngine` 6 trọng số)* | Một tiêu chí duy nhất không phản ánh đủ (chỉ xem text thì bỏ qua tin cũ quá hạn hoặc lệch lương). Trọng số tuyến tính cho phép cộng từng phần rõ ràng để tầng giải thích chỉ ra chính xác điểm nào kéo điểm lên. | • Minh bạch 100%, dễ giải thích<br>• Dễ điều chỉnh tỷ lệ `%` khi muốn ưu tiên tiêu chí mới | • Trọng số hiện đang cố định theo kinh nghiệm thiết kế, chưa tự học từ hành vi click/ứng tuyển của số đông người dùng. |
| **5. Nén nhu cầu bằng hàm log + Xếp thứ tự tiên quyết** *(`log1p(demand)` + duyệt đệ quy `prerequisites`)* | Nếu đếm thẳng số việc đang tuyển, kỹ năng quá đại trà (`Git`, `SQL`) sẽ đè bẹp kỹ năng chuyên sâu (`Kubernetes`). Dùng hàm `log` làm phẳng độ lệch; duyệt `prerequisites` đảm bảo không khuyên học nhảy cóc (`Docker/Linux` trước `Kubernetes`). | • Thứ tự học hợp lý, không bị ngược kiến thức<br>• Phản ánh nhu cầu tuyển dụng thật trong PostgreSQL | • Bảng môn tiên quyết (`prerequisites`) và thời lượng `2/4/4` tuần hiện vẫn khai báo thủ công. |
| **6. Luật từ khóa bỏ dấu + Đọc ngữ cảnh hồ sơ** *(Keyword Matching + `get_contextual_reply`)* | Nếu gọi GPT/Gemini API sẽ mất phí, phụ thuộc mạng/API key và có nguy cơ bịa thông tin việc làm. Luật từ khóa bỏ dấu trên `16` chủ đề chạy `<10ms`, lại tự đọc skill của user trong DB để gợi ý sát thực tế. | • Phản hồi `<10ms`, miễn phí 100%<br>• Chạy ổn định kể cả offline, không bịa thông tin | • Chỉ trả lời tốt quanh `16` chủ đề đã biên soạn, chưa trò chuyện tự do được như AI tạo sinh lớn. |

### 2.2 Tất cả các con số trong bài ở đâu ra? (Tách rõ: Đo thật vs Tham số thiết kế)

| Nhóm | Con số | Chính xác ở đâu ra? (File & Dòng) |
|---|---|---|
| **Đo thật từ dữ liệu** | **`289 → 275` CV mẫu** (7 nhóm: `99, 49, 36, 35, 22, 19, 15`) | File gốc [data/career_dataset.csv](../data/career_dataset.csv) (`289` dòng dữ liệu) được làm sạch thành [data/career_preprocessed.csv](../data/career_preprocessed.csv) (`275` mẫu sạch). |
| **Đo thật khi test** | **`83.64%` Accuracy** (`46/55`), Precision `83.94%`, Recall `83.64%`, F1 `83.43%` | Trong [ai/career_classifier.py](../ai/career_classifier.py) (`L204–L245`), tách `test_size=0.2` có phân tầng `stratify=y` (220 train / 55 test) *trước khi* fit TF-IDF, nên đo hoàn toàn độc lập trên `55` CV chưa từng học. |
| **Đếm từ code/DB** | **`266` kỹ năng chuẩn, `126` viết tắt, `277` vector cache, `43` bộ tài liệu, `16` chủ đề Chatbot** | Đếm trực tiếp từ `SKILL_LIST` & `SKILL_ALIASES` ([skill_extractor.py](../ai/skill_extractor.py)), `models/skill_names.json`, `RESOURCE_MAPPINGS` ([learning_resources.py](../ai/learning_resources.py)), [knowledge_base.json](../ai/chatbot/knowledge_base.json). Nhu cầu tuyển dụng (`market_demand`) đếm live từ bảng `job_skills` trong PostgreSQL. |
| **Đo kiểm thử thật** | **`111 / 111` Pytest**, **`21 / 21` trang UI** | Kết quả chạy trực tiếp bộ test [tests/](../tests) và script kiểm thử giao diện [test_ui_comprehensive.py](../test_ui_comprehensive.py). |
| **Tham số thiết kế** | **Trọng số `30 / 25 / 25 / 10 / 5 / 5%`** | Đặt trong `RankingWeights` ([ai/ranking.py](../ai/ranking.py) `L16–L23`) theo nguyên tắc **80%** cho chất lượng CV & kỹ năng (`30%` nội dung + `25%` khớp thẳng + `25%` gần nghĩa) và **20%** cho bối cảnh (`10%` ngành + `5%` tin mới + `5%` lương). Có thể đổi ngay tại class này. |
| **Tham số thiết kế** | **Ngưỡng `60%` (`0.6`) & `75%` (`0.75`)** | `confidence_threshold=0.6` ([career_classifier.py](../ai/career_classifier.py) `L57`): cao hơn hẳn mức đoán mò 7 lớp (`1/7 ≈ 14.3%`) để tránh cộng nhầm điểm ngành. `DEFAULT_SEMANTIC_THRESHOLD=0.75` ([skill_matcher.py](../ai/skill_matcher.py) `L20`): ngưỡng thực nghiệm đủ chặt để giữ `PyTorch ≈ TensorFlow` và loại các cặp khác hẳn nhau. |
| **Tham số thiết kế** | **Chu kỳ tin mới `30` ngày, thưởng ngành `1.2`, lộ trình `2/4/4` tuần** | `e^(-days_old/30)` ([ranking.py](../ai/ranking.py) `L159`) lấy chuẩn 1 tháng tuyển dụng; `category_boost=1.2` ([skill_gap.py](../ai/skill_gap.py) `L148–L163`) cộng thêm 20% cho kỹ năng lõi ngành; `2/4/4` tuần ([learning_resources.py](../ai/learning_resources.py) `L370–L389`) là mức ước lượng cho sinh viên tự học. |

---

## Phần 3: Kịch Bản Thuyết Trình Đầy Đủ 16 Slides (Nói cho Cô và Các bạn dễ hiểu)

> **Mẹo khi nói với cô:** Đừng đọc như học thuộc lòng. Hãy nói chậm vừa phải, nhìn slide theo từng mũi tên/con số, dùng đúng giọng trò chuyện *"Thưa cô..."* và nhấn mạnh **vì sao làm vậy**, **số lấy ở đâu** và **ưu nhược điểm thật** — cô sẽ đánh giá rất cao vì thấy bạn thật sự hiểu bài chứ không chỉ chạy code có sẵn.

### Slide 1 — IT Career Match (Trang bìa) *(~30 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Em xin chào cô và các bạn. Hôm nay em đại diện Nhóm 4 xin phép trình bày phần **Các chức năng AI và Hệ thống Gợi ý việc làm** trong đồ án **IT Career Match** ạ.
  > Nói một cách đơn giản, hệ thống này giúp sinh viên ngành Công nghệ Thông tin làm trọn 4 bước tự động: **đọc file CV → đoán xem mình hợp nhóm nghề nào → chấm điểm gợi ý việc làm phù hợp → và chỉ rõ kỹ năng nào còn thiếu để học bổ sung**.
  > Trên màn hình là 4 con số chính của phần AI bọn em làm được: bộ từ điển **266 kỹ năng IT** kèm **126 tên viết tắt**, mô hình đoán **7 nhóm nghề đạt độ chính xác 83.64%**, bộ chấm điểm việc làm theo **6 tiêu chí**, và toàn bộ hệ thống đã vượt qua **111 bài test tự động**. Để thấy rõ vì sao cần làm AI thay vì tìm kiếm bình thường, em xin phép sang Slide tiếp theo ạ."
- **👉 Trên màn hình:** Chỉ tay lần lượt qua 4 ô số (`266`, `83.64%`, `6 Tiêu chí`, `111 Bài test`).

---

### Slide 2 — Vì sao cần AI hỗ trợ tìm việc? *(~45 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Thưa cô, khi sinh viên tìm việc theo cách gõ từ khóa truyền thống thì hay gặp 4 vấn đề rất thực tế như bảng bên trái ạ:
  > Thứ nhất là **dễ nhầm tên kỹ năng**: ví dụ tìm chữ *Java* lại dính nhầm cả *JavaScript*, hoặc tìm *Kubernetes* thì lại bỏ sót các tin viết tắt là *k8s*.
  > Thứ hai là nhiều bạn sinh viên học nhiều môn, làm nhiều đồ án nhỏ nhưng **không tự định vị được mình hợp Backend, Data hay DevOps**.
  > Thứ ba là nếu chỉ đếm số từ giống nhau thì **chấm điểm rất phiến diện** — ví dụ bạn viết trong CV là *PyTorch* nhưng công ty ghi *TensorFlow*, hai công nghệ cùng làm AI nhưng tìm chữ thường lại cho 0 điểm.
  > Thứ tư là thấy điểm thấp nhưng **không biết thiếu kỹ năng nào quan trọng nhất để học trước**.
  > Tương ứng với 4 khó khăn đó, ở cột bên phải là 4 giải pháp AI mà nhóm em xây dựng, biến cả quy trình thành một luồng khép kín ạ."
- **👉 Trên màn hình:** Chỉ ngang từng cặp trái → phải từ dòng 1 xuống dòng 4.

---

### Slide 3 — Quy trình AI hoạt động từ đầu đến cuối *(~50 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Thưa cô, đây là bức tranh tổng thể 9 bước chạy từ lúc sinh viên đưa CV vào cho đến khi ra kết quả gợi ý.
  > Ở hàng trên, khi người dùng nộp file PDF, Word hoặc dán chữ trực tiếp: Bước 1 hệ thống rút chữ ra; Bước 2 nhặt sạch **266 kỹ năng** và quy các từ viết tắt về tên chuẩn; Bước 3 đưa vào mô hình máy học để đoán xem CV hợp với nhóm nghề nào trong **7 nghề**; Bước 4 so khớp kỹ năng cả trùng hệt lẫn gần nghĩa với từng công việc; rồi Bước 5 chấm điểm tổng hợp theo **6 tiêu chí** trên thang 0 đến 100.
  > Xuống hàng dưới, với các công việc cao điểm nhất, Bước 6 tìm xem bạn đang thiếu kỹ năng gì; Bước 7 tự viết lời giải thích bằng tiếng Việt để bạn hiểu vì sao mình hợp hay chưa hợp; Bước 8 xếp sẵn lộ trình học miễn phí; và Bước 9 lưu kết quả xuống cơ sở dữ liệu cũng như kết nối với Chatbot tư vấn.
  > Một điểm nhỏ nhưng rất thực tế là ở dòng cuối ạ: nếu sinh viên mới lập tài khoản **chưa kịp tải CV lên**, hệ thống vẫn tự lấy kỹ năng bạn ấy chọn trong Hồ sơ cá nhân để gợi ý bình thường chứ không bị trống trang."
- **👉 Trên màn hình:** Đưa tay/chuột đi theo mũi tên từ ô 1 → ô 5 rồi xuống ô 6 → ô 9.
- **📍 Code (nếu cô hỏi):** [ai/recommender.py](../ai/recommender.py) → `recommend_jobs_for_user()` (`L283–L440`), fallback ở `L294`.

---

### Slide 4 — Bước 1: Đọc CV & Nhặt kỹ năng chính xác *(~1 phút)*
- **🗣️ Lời nói đầy đủ:**
  > "Đi vào chi tiết Bước 1 là đọc và nhặt kỹ năng từ CV.
  > Sau khi rút chữ từ file PDF hoặc Word, tụi em xóa bớt email và link web cho đỡ nhiễu, nhưng **chủ ý giữ lại 3 ký tự đặc biệt là dấu cộng `+`, dấu thăng `#` và dấu chấm `.`** — vì nếu xóa sạch dấu câu như văn bản thường thì `C++` hay `C#` sẽ biến thành chữ `C`, còn `.NET` hay `Node.js` sẽ bị gãy tên.
  > Tiếp theo, ở phần nhặt kỹ năng, nhóm em chọn **thuật toán bắt trọn từ kết hợp từ điển** gồm **266 kỹ năng** và **126 tên viết tắt**. Vì sao tụi em không dùng kiểu tìm chuỗi đơn giản như `if 'java' in text` hay gọi AI lớn như GPT để đọc CV? Vì cách bắt trọn từ chạy dưới **1 mili-giây**, hoàn toàn miễn phí và không bao giờ tự bịa thêm kỹ năng không có trong CV.
  > Cô có thể thấy kết quả kiểm tra ở bảng bên phải: gặp chữ `'JavaScript dev'` hệ thống chỉ lấy đúng `javascript` chứ không dính nhầm `java`; gặp `'MySQL'` không tách nhầm thành `sql`; gặp chữ `'Rustacean'` thì bỏ qua không nhầm là biết ngôn ngữ `rust`; còn gặp viết tắt `'k8s, ts'` thì tự đổi về `kubernetes, typescript`.
  > Tất nhiên cách này cũng có **nhược điểm** là khi thị trường ra công nghệ mới tinh ngoài bộ 266 kỹ năng thì tụi em cần bổ sung thêm vào từ điển ạ."
- **👉 Trên màn hình:** Chỉ vào 3 bước bên trái rồi chỉ qua 4 dòng bảng bên phải và thanh Ưu/Nhược ở đáy.
- **📍 Code (nếu cô hỏi):** [ai/text_preprocessing.py](../ai/text_preprocessing.py) (`L28–L32`), [ai/skill_extractor.py](../ai/skill_extractor.py) (`_build_skill_pattern` `L480`, `extract_skills` `L515`).

---

### Slide 5 — Bước 2: Đoán nhóm nghề phù hợp từ CV *(~1 phút)*
- **🗣️ Lời nói đầy đủ:**
  > "Sang Bước 2 là bài toán đoán xem CV của sinh viên thuộc nhóm nghề nào trong **7 nhóm nghề IT**.
  > Tập dữ liệu gốc có 289 mẫu, sau khi làm sạch còn **275 CV mẫu** chia theo biểu đồ bên trái: nhóm *IT Khác* nhiều nhất là 99 mẫu, *DevOps/Cloud* 49 mẫu, cho tới *Bảo mật* 19 mẫu và *AI/ML* 15 mẫu. Tụi em tách **80% để máy học (220 CV)** và giữ riêng **20% (55 CV)** để chấm điểm độc lập.
  > Về mặt thuật toán, nhóm em chọn **TF-IDF kết hợp Hồi quy Logistic có cân bằng nhóm** thay vì dùng các mạng học sâu nặng như BERT. Lý do rất rõ ạ: dữ liệu mình chỉ có 275 mẫu, nếu dùng mạng học sâu thì máy rất dễ học vẹt trên tập nhỏ và tốn nhiều RAM khi chạy server; trong khi TF-IDF chấm điểm cao cho các từ khóa đặc trưng ngành (kể cả cụm 2 từ như *machine learning*), còn Hồi quy Logistic chỉ nặng vài MB, chạy vài mili-giây và bật chế độ cân bằng để ngành ít mẫu như *AI/ML* (15 mẫu) không bị ngành đông mẫu (99 mẫu) đè bẹp.
  > Kết quả trên 55 CV kiểm tra độc lập đạt **83.64% độ chính xác** (đoán đúng 46 trên 55 CV). Ngoài ra, nếu độ tự tin dưới **60%**, hệ thống không ép đoán bừa một ngành mà gợi ý **Top-3 nhóm nghề gần nhất** để sinh viên tham khảo. Nhược điểm hiện tại là do *AI/ML* và *Bảo mật* còn ít dữ liệu nên độ chính xác ở hai nhóm này có thể dao động khi gặp CV quá ngắn ạ."
- **👉 Trên màn hình:** Chỉ vào biểu đồ 7 thanh bên trái để cô thấy sự chênh lệch mẫu, rồi chỉ sang 4 ô chỉ số (`83.64%`, `83.94%`, `83.64%`, `83.43%`).
- **📍 Code (nếu cô hỏi):** [ai/career_classifier.py](../ai/career_classifier.py) (`L57–L60`, `train` `L176–L250`, `stratify=y` `L204`, `balanced` `L223`).

---

### Slide 6 — Bước 3: So khớp kỹ năng theo 3 cấp độ *(~55 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Thưa cô, ở Bước 3, nếu chỉ so xem hai chữ có giống hệt nhau không thì rất thiệt thòi cho sinh viên. Ví dụ nhà tuyển dụng ghi *Django* còn sinh viên ghi *Flask* — đều là web Python nhưng khác tên nên máy thường chấm 0 điểm.
  > Vì vậy tụi em thiết kế bộ so khớp **3 cấp độ đi từ nhanh đến thông minh**:
  > - **Cấp 1 (Trùng y hệt):** Hai bên cùng ghi `Python` là khớp ngay lập tức.
  > - **Cấp 2 (Hiểu viết tắt):** Nếu khác cách viết như `k8s` với `kubernetes`, hệ thống tự đối chiếu qua bảng 126 từ viết tắt.
  > - **Cấp 3 (Hiểu gần nghĩa):** Chỉ những kỹ năng nào vẫn chưa khớp ở Cấp 1 và Cấp 2 mới đưa qua mô hình ngôn ngữ đa ngữ (hiểu được cả tiếng Việt lẫn tiếng Anh) để đo độ gần nhau về mặt ý nghĩa; nếu giống từ **75% trở lên** thì ghi nhận là khớp tương đồng, ví dụ `PyTorch` gần với `TensorFlow`.
  > Để tránh việc mỗi lần sinh viên bấm gợi ý lại phải tính toán lại gây chậm web, tụi em đã **tính sẵn và lưu bộ nhớ cho 277 kỹ năng** vào file trên máy. Nhờ vậy lúc chạy thật tra cứu gần như tức thì, và nếu máy chủ mất mạng không tải được mô hình thì hệ thống tự lùi về Cấp 1 và Cấp 2 rất an toàn ạ."
- **👉 Trên màn hình:** Chỉ qua 3 thẻ Cấp 1 → Cấp 2 → Cấp 3 rồi chỉ vào hộp tối ưu `277 kỹ năng` bên dưới.
- **📍 Code (nếu cô hỏi):** [ai/skill_matcher.py](../ai/skill_matcher.py) (`L17–L56`, `match_skills` `L158`), [ai/embeddings_cache.py](../ai/embeddings_cache.py) (`L57–L132`).

---

### Slide 7 — Bước 4: Chấm điểm việc làm theo 6 tiêu chí *(~55 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Sau khi có kỹ năng và ngành nghề dự đoán, Bước 4 hệ thống chấm điểm từng công việc từ **0 đến 100** dựa trên **6 tiêu chí** như biểu đồ bên trái — cô có thể hình dung giống như một hội đồng 6 giám khảo cùng chấm một hồ sơ:
  > Trong đó **80% số điểm** dành cho năng lực chuyên môn: **30%** xem nội dung toàn CV có hợp văn phong mô tả công việc không; **25%** xem tỷ lệ kỹ năng trùng y hệt; và **25%** xem mức độ đáp ứng kể cả các kỹ năng gần nghĩa.
  > **20% số điểm còn lại** xét về bối cảnh thực tế: **10%** thưởng nếu công việc đúng nhóm nghề đã đoán; **5%** ưu tiên tin tuyển còn mới (đăng hôm nay được tối đa 1.0, để sau 30 ngày tự giảm còn khoảng 0.37 theo hàm mũ để đẩy tin cũ xuống); và **5%** xem mức lương có khớp với mong muốn của sinh viên không.
  > Lý do tụi em chọn công thức tổng hợp 6 trọng số này là vì nó rất minh bạch: cộng 6 phần lại ra ngay điểm trên thang 100, về sau muốn chỉnh tỷ trọng cũng rất dễ. Còn nhược điểm là các tỷ lệ `%` này hiện do nhóm thiết kế cố định chứ chưa tự điều chỉnh theo thói quen bấm xem của người dùng ạ."
- **👉 Trên màn hình:** Chỉ vào nhóm 3 thanh trên (80%) và nhóm 3 thanh dưới (20%), rồi chỉ công thức tổng.
- **📍 Code (nếu cô hỏi):** [ai/ranking.py](../ai/ranking.py) (`RankingWeights` `L16–L38`, `compute_signals` `L84–L174`, `compute_score` `L176`).

---

### Slide 8 — Thử chấm điểm 1 CV và 1 công việc (`60.90 / 100`) *(~55 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Để cô dễ hình dung các con số ở Slide 7 chạy thật như thế nào, em xin minh họa một ví dụ cụ thể ạ.
  > Giả sử bên trái là một sinh viên nhóm Backend biết 5 kỹ năng: *Python, Flask, PostgreSQL, Git, HTML*, nộp vào một tin tuyển *Junior Backend* đăng cách đây 5 ngày yêu cầu: *Python, Django, PostgreSQL, Docker, Redis*.
  > Lúc này hệ thống thấy trùng y hệt **2 kỹ năng** (*Python, PostgreSQL*), cộng thêm ở Cấp 3 hiểu *Flask* gần nghĩa với *Django* nên tính là đáp ứng **3 trên 5 kỹ năng (= 0.60)**, và còn thiếu *Docker, Redis*.
  > Nhìn sang bảng tính bên phải: nội dung giống nhau 0.68 nhân 30% được **20.40 điểm**; trùng y hệt được **6.25 điểm**; gần nghĩa 0.60 nhân 25% được **15.00 điểm**; đúng nhóm nghề Backend cộng tròn **10 điểm**; tin mới 5 ngày được **4.25 điểm**; và khớp lương được **5 điểm**. Cộng tất cả lại ta ra đúng **60.90 / 100 điểm** — và chỉ cần bạn ấy học thêm *Docker* thôi là điểm sẽ vượt ngưỡng 80 ạ."
- **👉 Trên màn hình:** Chỉ từ 2 hộp CV/Job bên trái sang từng dòng của cột *Đóng góp* bên phải và dừng ở kết quả `60.90 / 100`.

---

### Slide 9 — Bước 5: Tìm kỹ năng còn thiếu & Nên học gì trước? *(~50 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Thưa cô, khi một công việc thiếu kỹ năng như *Docker* hay *Redis* ở ví dụ vừa rồi, Bước 5 sẽ giải quyết tiếp câu hỏi: *thiếu những gì, bằng chứng ở đâu và nên học cái nào trước?*
  > Đầu tiên, hệ thống chia các kỹ năng công ty yêu cầu thành 3 nhóm rất rõ: **Đã có**, **Gần giống**, và **Còn thiếu** (tách riêng kỹ năng bắt buộc và kỹ năng ưu tiên). Thứ hai, với những kỹ năng đã có, hệ thống tự quay lại CV gốc **cắt đoạn văn xung quanh ±50 ký tự** để làm bằng chứng, tránh việc người dùng thắc mắc AI lấy ở đâu ra.
  > Thứ ba — phần quan trọng nhất là **xếp thứ tự ưu tiên học**: hệ thống đếm xem trong cơ sở dữ liệu có bao nhiêu công việc đang tuyển kỹ năng thiếu đó, cộng thêm 20% nếu thuộc kỹ năng cốt lõi của ngành. Ở đây tụi em dùng **hàm log để nén điểm nhu cầu** lại — tại sao phải nén ạ? Vì nếu đếm số việc trực tiếp, các kỹ năng quá đại trà như *Git* hay *SQL* xuất hiện ở hàng chục tin tuyển sẽ luôn đè bẹp các kỹ năng chuyên sâu như *Kubernetes*. Nhờ nén lại, thứ tự học trở nên hợp lý và sát thị trường thật hơn ạ."
- **👉 Trên màn hình:** Chỉ vào 3 thẻ `1. Chia 3 nhóm`, `2. Chỉ đúng câu trong CV`, `3. Xếp thứ tự` và dòng giải thích `Mẹo hay` bên dưới.
- **📍 Code (nếu cô hỏi):** [ai/skill_gap.py](../ai/skill_gap.py) (`calculate_priority_score` `L108–L167`, `find_cv_evidence` `L231–L258`).

---

### Slide 10 — Bước 6: AI tự giải thích lý do bằng tiếng Việt *(~40 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Thưa cô, điểm yếu của nhiều hệ gợi ý là giống như một 'hộp đen' — chỉ hiện mỗi con số `60.9%` mà không giải thích gì thêm.
  > Vì thế ở Bước 6, hệ thống tự động viết ra **5 phần giải thích bằng tiếng Việt hoàn chỉnh** để sinh viên đọc vào hiểu ngay: 1 là đánh giá chung (*trên 80% là Rất phù hợp, trên 60% là Phù hợp khá*); 2 là nhận xét có đúng ngành hay đang mở ra cơ hội chuyển hướng; 3 là liệt kê rõ điểm mạnh đang có; 4 là chỉ rõ kỹ năng thiếu kèm luôn con số *có bao nhiêu công ty đang tuyển kỹ năng này*; và 5 là gợi ý hành động học tập cùng 3 lý do kéo điểm cao nhất. Phần tóm tắt này được lưu thẳng vào cơ sở dữ liệu để sinh viên xem lại bất cứ lúc nào ạ."
- **👉 Trên màn hình:** Quét nhanh qua 5 khối từ 1 đến 5.
- **📍 Code (nếu cô hỏi):** [ai/explanation.py](../ai/explanation.py) (`generate_explanation` `L11–L181`).

---

### Slide 11 — Bước 7: Tài liệu miễn phí & Lộ trình 3 giai đoạn *(~45 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Sau khi biết thiếu gì, Bước 7 hệ thống nối thẳng tới kho **43 kỹ năng IT đã tuyển chọn sẵn link học miễn phí** từ các nguồn uy tín như tài liệu chính thức, freeCodeCamp, Coursera hay YouTube — và có thêm **6 trang dự phòng** nên gặp kỹ năng mới vẫn có nguồn để học.
  > Đặc biệt, để sinh viên không học nhảy cóc — ví dụ chưa biết *Linux* và *Docker* mà nhảy thẳng vào học *Kubernetes* — tụi em viết thuật toán **sắp xếp môn dễ làm nền tảng lên trước, môn khó ra sau**, rồi chia gọn thành **lộ trình 3 giai đoạn**: Nền tảng (2 tuần), Kỹ năng chính (4 tuần) và Nâng cao (4 tuần). Nhược điểm của phần này là bảng môn nào cần học trước hiện vẫn đang khai báo thủ công và thời lượng tuần mang tính ước lượng tham khảo ạ."
- **👉 Trên màn hình:** Chỉ vào chuỗi `Linux + Docker → Kubernetes` ở góc phải trên, rồi chỉ xuống 3 thẻ Giai đoạn `2 tuần → 4 tuần → 4 tuần`.
- **📍 Code (nếu cô hỏi):** [ai/learning_resources.py](../ai/learning_resources.py) (`RESOURCE_MAPPINGS` `L27`, `get_learning_path` `L314–L407`).

---

### Slide 12 — Bước 8: Chatbot tư vấn hướng nghiệp *(~45 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Bên cạnh hệ thống gợi ý, tụi em tích hợp thêm Chatbot ở góc dưới màn hình để trả lời nhanh các câu hỏi hướng nghiệp của sinh viên trên **16 chủ đề thực tế** như cách viết CV, lộ trình học Frontend/Backend/DevOps, chuẩn bị phỏng vấn hay đàm phán lương.
  > Về mặt kỹ thuật, thay vì gọi các API AI trả phí bên ngoài như GPT, tụi em tự viết bộ **bỏ dấu tiếng Việt và khớp từ khóa** nên dù sinh viên gõ có dấu hay không dấu hệ thống đều hiểu, trả lời dưới **10 mili-giây**, **miễn phí 100% và không bao giờ bịa thông tin**.
  > Điểm hay nữa là Chatbot **nhớ được kỹ năng của người dùng**: trước khi trả lời, bot tự đọc lại kỹ năng trong Hồ sơ và CV mới nhất của bạn ấy để gắn thêm lời khuyên riêng ở cuối câu. Tất nhiên nhược điểm là ngoài 16 chủ đề đã soạn thì bot chưa trò chuyện tự do như AI tạo sinh lớn được ạ."
- **👉 Trên màn hình:** Chỉ sang 2 thẻ: Trái (hiểu tiếng Việt nhanh, `<10ms`) và Phải (tư vấn theo hồ sơ user).
- **📍 Code (nếu cô hỏi):** [ai/chatbot/engine.py](../ai/chatbot/engine.py) (`L51`, `L124`, `L175`) & [app/routes/chatbot.py](../app/routes/chatbot.py) (`L22–L65`).

---

### Slide 13 — Chọn thuật toán gì? Tại sao? Ưu & Nhược? *(~55 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Thưa cô, Slide 13 này tổng kết lại toàn bộ 6 quyết định chọn thuật toán của nhóm em để cô dễ theo dõi và đánh giá ạ.
  > Xuyên suốt cả đồ án, tiêu chí chọn thuật toán của tụi em là **phù hợp với quy mô dữ liệu hiện có (275 CV), chạy nhanh để người dùng không phải chờ, minh bạch dễ giải thích và chạy ổn định khi triển khai thật**.
  > Nhờ vậy từ khâu nhặt kỹ năng (<1ms), đoán 7 nghề (83.64%), so gần nghĩa (cache sẵn 277 kỹ năng), đến chấm điểm 6 tiêu chí, xếp thứ tự học và Chatbot (<10ms) đều khớp chặt với nhau, đồng thời tụi em cũng nhìn thẳng các nhược điểm ở cột ngoài cùng bên phải để định hướng nâng cấp ở Slide cuối ạ."
- **👉 Trên màn hình:** Quét tay theo cột *Tại sao chọn?*, *Ưu điểm*, *Nhược điểm* của bảng tổng hợp.

---

### Slide 14 — Tất cả các con số trong bài ở đâu ra? *(~55 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Thưa cô, để trả lời rõ ràng câu hỏi **'tất cả các con số trên slide từ đâu mà có?'**, tụi em tách riêng thành 2 cột rất minh bạch trên Slide 14:
  > **Bên trái là những con số ĐO THẬT từ dữ liệu và chạy kiểm tra:** `289` CV gốc lọc sạch thành `275` CV mẫu trong file CSV; tỷ lệ đoán đúng `83.64%` (`46/55`) là đo hoàn toàn độc lập trên `20%` tập test tách riêng từ đầu chứ không cho máy học trước; `266` kỹ năng, `126` viết tắt, `43` tài liệu, `16` chủ đề là đếm trực tiếp từ code; còn `111` bài test và `21` trang web là kết quả chạy kiểm thử thật.
  > **Bên phải là các THAM SỐ THIẾT KẾ có căn cứ thực tế và sửa lại được dễ dàng:** ví dụ tỷ lệ `30/25/25/10/5/5%` theo nguyên tắc `80%` chuyên môn + `20%` bối cảnh; chu kỳ tin mới `30` ngày lấy theo chuẩn 1 đợt tuyển dụng 1 tháng; ngưỡng tin cậy `60%` và gần nghĩa `75%` để cân bằng giữa không đoán bừa và không bỏ sót quá nhiều; hay thưởng ngành `+20%` và lộ trình `2 + 4 + 4` tuần ước lượng cho sinh viên tự học ạ."
- **👉 Trên màn hình:** Chỉ rõ ranh giới giữa Cột 1 (*Đo thật*) và Cột 2 (*Tham số thiết kế*).

---

### Slide 15 — Hệ thống chạy nhanh, ổn định & đã kiểm tra kỹ *(~40 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Về mặt vận hành thực tế, để hệ thống chạy mượt mà khi nhiều sinh viên dùng cùng lúc, tụi em tối ưu 4 điểm ở bên trái: gom truy vấn cơ sở dữ liệu lại làm 1 lần thay vì hỏi từng việc; nạp mô hình và 277 kỹ năng sẵn trong bộ nhớ; tự lùi về so khớp tên và viết tắt nếu bị mất mạng; và dùng kết nối dùng chung để chịu tải ổn định.
  > Toàn bộ mã nguồn AI và bảo mật web đã được kiểm chứng bằng **111 trên 111 bài test tự động** đạt 100% cùng **21 trên 21 màn hình giao diện** hoạt động ổn định không lỗi ạ."
- **👉 Trên màn hình:** Chỉ vào 2 con số lớn màu xanh `111 / 111` và `21 / 21`.
- **📍 Code (nếu cô hỏi):** Batch SQL tại [ai/recommender.py](../ai/recommender.py) (`L329–L351`); thư mục [tests/](../tests).

---

### Slide 16 — Điểm cần cải thiện & Hướng phát triển *(~45 giây)*
- **🗣️ Lời nói đầy đủ:**
  > "Cuối cùng, nhóm em cũng nhìn nhận thẳng 3 điểm còn hạn chế để tiếp tục cải thiện sau đồ án: Một là tập dữ liệu học nghề mới có **275 CV**, hai ngành *AI/ML* và *Bảo mật* còn ít mẫu; Hai là bộ từ điển kỹ năng vẫn cần cập nhật khi xuất hiện công nghệ mới; và Ba là hiện hệ thống gợi ý dựa trên nội dung CV và tin tuyển, chưa học theo hành vi của số đông người dùng khác.
  > Trong hướng phát triển tiếp theo ở cột bên phải, tụi em dự kiến thu thập thêm **hơn 1.000 CV thật**, bổ sung gợi ý theo hành vi cộng đồng (xem nhiều, nộp nhiều), nâng cấp Chatbot để tra cứu trực tiếp các tin tuyển dụng mới nhất trong cơ sở dữ liệu, và thêm chấm điểm bố cục CV.
  > Phần trình bày slide của nhóm em xin phép kết thúc tại đây. Em cảm ơn cô và các bạn đã lắng nghe, và em xin phép chuyển sang phần **Demo trực tiếp trên trang web** và lắng nghe câu hỏi của cô ạ."
- **👉 Trên màn hình:** Chuyển qua trình duyệt đã mở sẵn trang web IT Career Match để Demo.

---

## Phần 4: Kịch bản Live Demo nhanh (3 phút)

1. **Upload CV (`/cv/upload` hoặc `/cv/parse-text`):** Tải CV mẫu → chỉ nhanh danh sách kỹ năng vừa tách & ngành nghề dự đoán.
2. **Xem Gợi ý (`/cv/recommendations`):** Chỉ vào Job đứng đầu (`Match Score %`, đúng ngành, kỹ năng xanh đã có, kỹ năng thiếu).
3. **Xem Skill Gap & Lộ trình (`/cv/gap-analysis/<job_id>`):** Chỉ vào giải thích tiếng Việt, đoạn trích bằng chứng từ CV, và lộ trình học 3 giai đoạn kèm link miễn phí.
4. **Mở Chatbot (góc phải dưới):** Gõ không dấu `"viet cv backend"` hoặc bấm chip → bot trả lời ngay `<10ms` kèm gợi ý theo kỹ năng của tài khoản.

---

## Phần 5: 10 Câu Hỏi Phản Biện (Trả lời ngắn 1–2 câu)

1. **Sao dùng TF-IDF + Logistic Regression mà không dùng BERT?**  
   → Dữ liệu `275` mẫu dùng Deep Learning dễ overfit và nặng RAM; TF-IDF + LogReg nhẹ vài MB, chạy vài ms, dễ giải thích và đạt **83.64% Accuracy**.
2. **Làm sao lớp ít mẫu (`AI/ML` 15 mẫu) không bị lớp `Other IT` (99 mẫu) đè?**  
   → Dùng `stratify=y` khi chia 80/20 và bật `class_weight="balanced"` trong `LogisticRegression` để tăng trọng số phạt cho lớp ít mẫu.
3. **Nếu CV không rõ ngành (xác suất `< 0.6`) thì sao?**  
   → `predict()` trả `None` để tránh cộng nhầm điểm `career_match` (10%), nhưng vẫn trả `predict_top_k(k=3)` cho người dùng tham khảo.
4. **Có bị rò rỉ dữ liệu (data leakage) khi đo 83.64% không?**  
   → Không: `train_test_split` chạy **trước** (`L204`) rồi `TfidfVectorizer` mới `fit_transform` riêng trên 220 mẫu train (`L217`), tách biệt hoàn toàn 55 mẫu test.
5. **Sao cần cả `skill_jaccard` (25%) lẫn `skill_semantic` (25%)?**  
   → Jaccard thưởng cho việc khớp đúng chính xác tên công nghệ, còn Semantic (cấp 3) giúp ứng viên dùng framework tương đương (`Flask ↔ Django`) không bị 0 điểm oan.
6. **Chạy SentenceTransformer có làm web chậm hoặc lỗi khi mất mạng không?**  
   → Đã pre-compute sẵn `277` vector vào `skill_embeddings.npy` để tra NumPy tức thì, ưu tiên `local_files_only=True`, và có fallback Exact+Alias nếu offline.
7. **Tại sao Priority Score lại dùng `log1p(market_demand)`?**  
   → Để nén độ lệch giữa skill đại trà (`Git`, `SQL`) với skill chuyên sâu (`Kubernetes`), giúp kỹ năng chuyên ngành vẫn lên đầu ưu tiên.
8. **Sinh viên mới tạo tài khoản chưa upload CV thì gợi ý kiểu gì?**  
   → `recommend_jobs_for_user()` tự fallback sang danh sách kỹ năng đã chọn ở Profile (`L294`).
9. **Sao Chatbot dùng rule-based thay vì gọi GPT/Gemini API?**  
   → Đảm bảo tốc độ `<10ms`, chi phí bằng 0, không phụ thuộc API key khi chấm bài và không bịa thông tin (hallucination).
10. **Làm sao tránh lỗi N+1 query khi danh sách Job nhiều lên?**  
    → `recommender.py` batch-load toàn bộ `job_skills` (`WHERE js.job_id IN (...)`) và `market_demand` một lần duy nhất cho Top-K (`L329–L351`).

---

## Phần 6: Cheat-Sheet Mở Code Nhanh (`Ctrl + G`)

| Khi giảng viên hỏi mở code chỗ... | Mở file & nhảy dòng | Điểm cần chỉ tay |
|---|---|---|
| **1. Đọc PDF/DOCX & giữ `C++`, `C#`** | [ai/cv_parser.py](../ai/cv_parser.py) (`L4–L27`)<br>[ai/text_preprocessing.py](../ai/text_preprocessing.py) (`L28–L32`) | `read_pdf`, `read_docx`, regex giữ `+#.` |
| **2. Tách skill không nhầm `JavaScript`→`Java`** | [ai/skill_extractor.py](../ai/skill_extractor.py) (`L322–L544`) | `SKILL_ALIASES`, `_build_skill_pattern` (`\b`), `extract_skills` |
| **3. Train & đánh giá TF-IDF + Logistic Regression** | [ai/career_classifier.py](../ai/career_classifier.py) (`L57–L60`, `L176–L250`) | `confidence_threshold=0.6`, `stratify=y` (`L204`), `balanced` (`L223`) |
| **4. So khớp ngữ nghĩa `MiniLM-L12-v2`** | [ai/skill_matcher.py](../ai/skill_matcher.py) (`L17–L56`, `L158–L240`) | `DEFAULT_EMBEDDING_MODEL`, `local_files_only=True`, `match_skills` |
| **5. Cache `277` vector embedding** | [ai/embeddings_cache.py](../ai/embeddings_cache.py) (`L13–L140`) | `EmbeddingsCache.load()` đọc `.npy` + `@lru_cache` |
| **6. Công thức 6 trọng số `0–100`** | [ai/ranking.py](../ai/ranking.py) (`L16–L38`, `L84–L192`) | `RankingWeights`, `compute_signals` (`recency` `L159`), `compute_score` |
| **7. Luồng chính & Batch SQL tránh N+1** | [ai/recommender.py](../ai/recommender.py) (`L283–L440`)<br>[app/routes/cv.py](../app/routes/cv.py) (`L191–L204`) | `recommend_jobs_for_user`, fallback `L294`, batch SQL `L329–L351` |
| **8. Skill Gap, bằng chứng CV & `log1p`** | [ai/skill_gap.py](../ai/skill_gap.py) (`L108–L167`, `L231–L258`, `L340`) | `calculate_priority_score` (`L135`), `find_cv_evidence` (`±50` chars) |
| **9. Explainable AI & Lộ trình 3 Phase** | [ai/explanation.py](../ai/explanation.py) (`L11–L181`)<br>[ai/learning_resources.py](../ai/learning_resources.py) (`L314–L407`) | `generate_explanation`, `get_learning_path` (`prerequisites` `L332`) |
| **10. Chatbot bỏ dấu & đọc skill user** | [ai/chatbot/engine.py](../ai/chatbot/engine.py) (`L51–L227`)<br>[app/routes/chatbot.py](../app/routes/chatbot.py) (`L22–L65`) | `normalize_vietnamese`, `get_contextual_reply`, `/api/chatbot` |
