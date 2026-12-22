"""
Comprehensive unit and integration tests for the upgraded IT Career Match chatbot:
- Entity extraction & Vietnamese normalization
- PostgreSQL SQL & blueprint URL safety
- DB job search, salary stats (Decimal), skill inquiry, and overview (mocked get_cursor)
- CV evaluation redirection (/cv/upload, /cv/recommendations, /profile/dashboard)
- Career advice & knowledge base routing/matching (including word boundaries & tie-breaking)
- Multi-turn context (search -> detail -> load more -> reset)
- Flask API endpoints (/api/chatbot, /api/chatbot/reset, /api/chatbot/history)
- Frontend HTML/JS/CSS safety & contract checks
"""
from contextlib import contextmanager
from decimal import Decimal
from pathlib import Path
from unittest.mock import MagicMock, patch
from urllib.parse import parse_qs, urlparse

import pytest

from ai.chatbot.engine import (
    calculate_match_score,
    find_best_match,
    get_bot_reply,
    get_bot_response,
    get_contextual_reply,
)
from ai.chatbot_engine import (
    build_job_query_conditions,
    build_jobs_page_url,
    extract_entities,
    generate_chatbot_response,
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def _make_mock_cursor(fetchone_results=None, fetchall_results=None):
    """Build a fake dict_row psycopg cursor recording executed (sql, params)."""
    cur = MagicMock()
    cur.executed = []

    def _execute(sql, params=None):
        cur.executed.append((sql, params))

    cur.execute.side_effect = _execute
    if fetchone_results is not None:
        cur.fetchone.side_effect = list(fetchone_results)
    if fetchall_results is not None:
        cur.fetchall.side_effect = list(fetchall_results)
    return cur


def _patch_get_cursor(cur):
    """Return a context-manager factory compatible with `with get_cursor() as cur:`."""
    @contextmanager
    def _fake_get_cursor(commit=False):
        yield cur

    return patch("ai.chatbot_engine.get_cursor", _fake_get_cursor)


def _sample_job(
    job_id=101,
    title="Python Backend Developer",
    company="TechNova Solutions",
    location="TP. Hồ Chí Minh",
    category="Backend Development",
    level="Junior",
    job_type="Full-time",
    experience="1 - 2 năm",
    salary_min=15_000_000,
    salary_max=22_000_000,
    salary_text="15 - 22 triệu",
    skills="Python, Flask, PostgreSQL, Docker",
    deadline="2026-12-31",
    description="Phát triển REST API và tối ưu hệ thống backend.",
    requirements="Thành thạo Python, SQL, Git.",
    benefits="Thưởng tháng 13, bảo hiểm đầy đủ.",
):
    return {
        "job_id": job_id,
        "title": title,
        "company": company,
        "location": location,
        "job_type": job_type,
        "category": category,
        "level": level,
        "experience": experience,
        "salary_min": salary_min,
        "salary_max": salary_max,
        "salary_text": salary_text,
        "skills": skills,
        "deadline": deadline,
        "description": description,
        "requirements": requirements,
        "benefits": benefits,
    }


# =========================================================
# 1. Entity Extraction
# =========================================================

class TestEntityExtraction:
    """Verify entity extraction for Vietnamese job-search & salary queries."""

    def test_extract_backend_hcm(self):
        entities = extract_entities("tìm việc backend ở hcm")
        assert entities["category"] == "Backend Development"
        assert entities["location"] == "TP. Hồ Chí Minh"
        assert entities["min_salary"] is None
        assert entities["max_salary"] is None

    def test_extract_salary_backend_hcm(self):
        entities = extract_entities("mức lương backend ở hcm")
        assert entities["category"] == "Backend Development"
        assert entities["location"] == "TP. Hồ Chí Minh"
        assert entities["min_salary"] is None
        assert entities["max_salary"] is None

    def test_extract_python_min_salary(self):
        entities = extract_entities("việc làm python lương trên 15 triệu")
        assert "Python" in entities["skills"]
        assert entities["min_salary"] == 15_000_000
        assert entities["max_salary"] is None

    def test_extract_salary_range(self):
        entities = extract_entities("việc làm java lương từ 10 đến 15 triệu ở hà nội")
        assert "Java" in entities["skills"]
        assert entities["location"] == "Hà Nội"
        assert entities["min_salary"] == 10_000_000
        assert entities["max_salary"] == 15_000_000

    def test_extract_intern_fresher_and_no_experience(self):
        e1 = extract_entities("Việc làm Thực tập / Fresher")
        assert e1["level"] == "Intern / Fresher"

        e2 = extract_entities("việc làm không yêu cầu kinh nghiệm remote")
        assert e2["no_experience"] is True
        assert e2["location"] == "Remote"

    def test_extract_ordinal_and_job_id(self):
        assert extract_entities("chi tiết công việc số 1")["ordinal"] == 0
        assert extract_entities("xem công việc số 3")["ordinal"] == 2
        assert extract_entities("chi tiết job #42")["job_id"] == 42


# =========================================================
# 2. PostgreSQL SQL Safety & Blueprint URLs
# =========================================================

class TestSQLAndUrlSafety:
    """Verify psycopg3 SQL safety (%s, ILIKE, %% escaping) and Flask blueprint URLs."""

    @pytest.mark.parametrize(
        "filters",
        [
            {"category": "Backend Development", "location": "TP. Hồ Chí Minh"},
            {"level": "Intern / Fresher"},
            {"level": "Intern", "job_type": "Internship"},
            {"no_experience": True, "location": "Hà Nội"},
            {"skills": ["Python", "SQL"], "min_salary": 15_000_000},
            {"company": "TechNova Solutions", "max_salary": 20_000_000},
        ],
    )
    def test_sql_uses_pg_placeholders_and_valid_psycopg_escaping(self, filters):
        from psycopg._queries import PostgresQuery
        from psycopg.adapt import Transformer

        where, params = build_job_query_conditions(filters)
        where_sql = " AND ".join(where)

        assert "?" not in where_sql
        if "LIKE" in where_sql.upper():
            # Ensure case-insensitive ILIKE is used rather than bare LIKE
            assert " ILIKE " in where_sql

        # Validate SQL + params with psycopg3's query converter (catches unescaped %)
        count_sql = f"SELECT COUNT(*) AS total FROM jobs WHERE {where_sql}"
        list_sql = f"SELECT * FROM jobs WHERE {where_sql} LIMIT %s OFFSET %s"
        PostgresQuery(Transformer()).convert(count_sql, params)
        PostgresQuery(Transformer()).convert(list_sql, params + [5, 0])

    def test_build_jobs_page_url_uses_keyword_and_trailing_slash(self):
        url = build_jobs_page_url({
            "category": "Backend Development",
            "location": "TP. Hồ Chí Minh",
            "skills": ["Python"],
            "min_salary": 15_000_000,
        })
        parsed = urlparse(url)
        qs = parse_qs(parsed.query)
        assert parsed.path == "/jobs/"
        assert qs["category"] == ["Backend Development"]
        assert qs["location"] == ["TP. Hồ Chí Minh"]
        assert qs["keyword"] == ["Python"]
        assert "q" not in qs
        assert qs["salary_min"] == ["15000000"]


# =========================================================
# 3. DB Job Search (Mocked get_cursor)
# =========================================================

class TestDBJobSearch:
    """Verify PostgreSQL job search responses, action links, and context."""

    def test_search_backend_hcm_returns_jobs_and_links(self):
        jobs = [
            _sample_job(job_id=139, title="Backend Developer", company="TechNova Solutions"),
            _sample_job(job_id=140, title="Python Backend Engineer", company="FutureSoft"),
        ]
        cur = _make_mock_cursor(
            fetchone_results=[{"total": 2}],
            fetchall_results=[jobs],
        )

        with _patch_get_cursor(cur):
            res, ctx = generate_chatbot_response("tìm việc backend ở hcm")

        assert "TÌM THẤY 2 CÔNG VIỆC PHÙ HỢP" in res["reply"]
        assert "Backend Developer" in res["reply"]
        assert "Python Backend Engineer" in res["reply"]

        urls = [a["url"] for a in res["actions"]]
        assert "/jobs/139" in urls
        assert "/jobs/140" in urls

        filtered_links = [u for u in urls if u.startswith("/jobs/?")]
        assert len(filtered_links) == 1
        qs = parse_qs(urlparse(filtered_links[0]).query)
        assert qs["category"] == ["Backend Development"]
        assert qs["location"] == ["TP. Hồ Chí Minh"]

        assert ctx["last_intent"] == "job_search"
        assert ctx["last_job_ids"] == [139, 140]
        assert ctx["total_last_search"] == 2

    def test_search_with_five_jobs_preserves_see_all_filtered_link(self):
        jobs = [_sample_job(job_id=200 + i, title=f"Backend Dev #{i}") for i in range(1, 6)]
        cur = _make_mock_cursor(
            fetchone_results=[{"total": 12}],
            fetchall_results=[jobs],
        )

        with _patch_get_cursor(cur):
            res, ctx = generate_chatbot_response("tìm việc backend ở hcm")

        urls = [a["url"] for a in res["actions"]]
        assert any(u.startswith("/jobs/20") for u in urls)
        filtered_links = [u for u in urls if u.startswith("/jobs/?")]
        assert len(filtered_links) == 1, f"Expected filtered /jobs/? link in actions, got {urls}"
        qs = parse_qs(urlparse(filtered_links[0]).query)
        assert qs["category"] == ["Backend Development"]
        assert qs["location"] == ["TP. Hồ Chí Minh"]
        assert ctx["total_last_search"] == 12

    def test_search_fallback_with_four_jobs_preserves_see_all_link(self):
        fb_jobs = [_sample_job(job_id=250 + i, title=f"Backend Fallback #{i}") for i in range(1, 5)]
        cur = _make_mock_cursor(
            fetchone_results=[{"total": 0}, {"total": 4}],
            fetchall_results=[[], fb_jobs],
        )

        with _patch_get_cursor(cur):
            res, _ = generate_chatbot_response("tìm việc backend ở đà nẵng")

        urls = [a["url"] for a in res["actions"]]
        assert "/jobs/" in urls
        assert len(urls) <= 4


# =========================================================
# 4. DB Salary Inquiry (Decimal Handling)
# =========================================================

class TestDBSalaryInquiry:
    """Verify salary statistics queries and psycopg Decimal conversion."""

    def test_salary_backend_hcm_with_decimal_avg(self):
        stats = {
            "count_jobs": 4,
            "min_sal": 10_000_000,
            "max_sal": 25_000_000,
            "avg_sal": Decimal("18500000.00"),
        }
        top_jobs = [
            _sample_job(job_id=55, title="Backend Developer", salary_text="18 - 25 triệu"),
        ]
        cur = _make_mock_cursor(
            fetchone_results=[stats],
            fetchall_results=[top_jobs],
        )

        with _patch_get_cursor(cur):
            res, ctx = generate_chatbot_response("mức lương backend ở hcm")

        assert "THỐNG KÊ MỨC LƯƠNG THỰC TẾ" in res["reply"]
        assert "~10 triệu VNĐ" in res["reply"]
        assert "~25 triệu VNĐ" in res["reply"]
        assert "~18.5 triệu VNĐ" in res["reply"]
        assert any(a["url"] == "/jobs/55" for a in res["actions"])
        assert ctx["last_intent"] == "job_salary"
        assert ctx["last_job_ids"] == [55]

    def test_salary_fresher_with_decimal_avg(self):
        stats = {
            "count_jobs": 10,
            "min_sal": 8_000_000,
            "max_sal": 20_000_000,
            "avg_sal": Decimal("13750000.5"),
        }
        top_jobs = [
            _sample_job(job_id=77, title="Fresher Java Developer", level="Fresher", salary_text="12 - 20 triệu"),
        ]
        cur = _make_mock_cursor(
            fetchone_results=[stats],
            fetchall_results=[top_jobs],
        )

        with _patch_get_cursor(cur):
            res, ctx = generate_chatbot_response("lương fresher bao nhiêu")

        assert "cấp độ Fresher" in res["reply"]
        assert "~13.8 triệu VNĐ" in res["reply"]
        assert any(a["url"] == "/jobs/77" for a in res["actions"])
        assert ctx["filters"]["level"] == "Fresher"

    def test_salary_inquiry_empty_results_returns_fallback_guide(self):
        cur = _make_mock_cursor(
            fetchone_results=[{"count_jobs": 0, "min_sal": None, "max_sal": None, "avg_sal": None}],
            fetchall_results=[[]],
        )

        with _patch_get_cursor(cur):
            res, _ = generate_chatbot_response("mức lương game developer ở đà nẵng")

        assert "THÔNG TIN MỨC LƯƠNG" in res["reply"]
        assert any(a["url"] == "/jobs/?sort=salary_high" for a in res["actions"])


# =========================================================
# 5. CV Evaluation Redirect
# =========================================================

class TestCVEvaluationRedirect:
    """Verify CV evaluation / career-fit questions redirect to web AI tools."""

    @pytest.mark.parametrize(
        "query",
        [
            "CV của tôi đang như thế nào?",
            "đánh giá CV của mình",
            "kỹ năng của mình hợp nghề gì",
            "mình biết python, sql thì hợp nghề gì",
            "review CV giúp mình",
        ],
    )
    def test_cv_evaluation_redirects_to_blueprint_urls(self, query):
        res, _ = generate_chatbot_response(query)

        assert "ĐÁNH GIÁ CV" in res["reply"]
        urls = [a["url"] for a in res["actions"]]
        assert "/cv/upload" in urls
        assert "/cv/recommendations" in urls
        assert "/profile/dashboard" in urls

        # Ensure legacy pre-blueprint URLs never appear
        for bad in ("/upload-cv", "/recommendations", "/profile"):
            assert bad not in urls


# =========================================================
# 6. Career Advice & Knowledge Base
# =========================================================

class TestCareerAdviceAndKnowledgeBase:
    """Verify KB matching accuracy, tie-breaking, contextual reply, and routing."""

    def test_cv_template_frontend_wins_over_cv_guide(self):
        match = find_best_match("cách viết cv frontend")
        assert match is not None
        assert match["id"] == "cv_template_frontend"

        res, ctx = generate_chatbot_response("cách viết cv frontend")
        assert "Template CV Frontend Developer" in res["reply"]
        assert ctx["last_intent"] == "knowledge_base"
        assert any(a["url"] == "/cv/upload" for a in res["actions"])

    def test_roadmap_backend_routes_to_kb_not_job_search(self):
        res, ctx = generate_chatbot_response("lộ trình học backend")
        assert "Backend Developer Roadmap" in res["reply"]
        assert ctx["last_intent"] == "knowledge_base"

    def test_roadmap_machine_learning_matches_ai_ml_entry(self):
        match = find_best_match("lộ trình học machine learning")
        assert match is not None
        assert match["id"] == "skill_roadmap_ai_ml"

        res, ctx = generate_chatbot_response("lộ trình học machine learning")
        assert "AI / Machine Learning Engineer Roadmap" in res["reply"]
        assert ctx["last_intent"] == "knowledge_base"

    def test_salary_negotiation_routes_to_kb_not_db_salary(self):
        res, ctx = generate_chatbot_response("đàm phán lương")
        assert "Đàm phán lương IT hiệu quả" in res["reply"]
        assert ctx["last_intent"] == "knowledge_base"

    def test_word_boundary_prevents_false_partial_match(self):
        # "backend" must NOT partially match "back end cv"
        score = calculate_match_score("viec lam backend", ["back end cv"])
        assert score == 0.0

    def test_contextual_reply_supports_list_of_str_and_list_of_dict(self):
        with (
            patch("ai.chatbot.engine.get_user_skills", return_value=["Python", "SQL"]),
            patch("ai.chatbot.engine.get_user_cvs", return_value=[{"extracted_skills": ["React"]}]),
        ):
            reply = get_contextual_reply(42, "lộ trình học backend", "Base reply")
        assert "backend" in reply.lower()
        assert "frontend" in reply.lower()

        with (
            patch("ai.chatbot.engine.get_user_skills", return_value=[{"skill_name": "Docker"}]),
            patch("ai.chatbot.engine.get_user_cvs", return_value=[{"extracted_skills": [{"skill_name": "PyTorch"}]}]),
        ):
            reply2 = get_contextual_reply(42, "lộ trình học devops", "Base reply")
        assert "devops" in reply2.lower()
        assert "data/ai" in reply2.lower()

    def test_get_bot_reply_backward_compatible_wrapper(self):
        reply = get_bot_reply("đàm phán lương")
        assert isinstance(reply, str)
        assert "Đàm phán lương" in reply


# =========================================================
# 7. Multi-Turn Context (Search -> Detail -> Load More -> Reset)
# =========================================================

class TestMultiTurnContext:
    """Verify multi-turn conversation state through Flask session and reset."""

    def test_search_detail_load_more_and_reset_flow(self, app):
        page1_jobs = [
            _sample_job(job_id=301, title="Backend Engineer 1"),
            _sample_job(job_id=302, title="Backend Engineer 2"),
            _sample_job(job_id=303, title="Backend Engineer 3"),
            _sample_job(job_id=304, title="Backend Engineer 4"),
            _sample_job(job_id=305, title="Backend Engineer 5"),
        ]
        page2_jobs = [
            _sample_job(job_id=306, title="Backend Engineer 6"),
        ]

        client = app.test_client()

        # Turn 1: Search
        cur1 = _make_mock_cursor(
            fetchone_results=[{"total": 6}],
            fetchall_results=[page1_jobs],
        )
        with _patch_get_cursor(cur1):
            r1 = client.post("/api/chatbot", json={"message": "tìm việc backend ở hcm"})
        assert r1.status_code == 200
        d1 = r1.get_json()
        assert "Backend Engineer 1" in d1["reply"]
        assert "Hiển thị kết quả 1–5" in d1["reply"]

        # Turn 2: Detail of job #1 from context["last_job_ids"]
        cur2 = _make_mock_cursor(fetchone_results=[page1_jobs[0]])
        with _patch_get_cursor(cur2):
            r2 = client.post("/api/chatbot", json={"message": "chi tiết công việc số 1"})
        assert r2.status_code == 200
        d2 = r2.get_json()
        assert "CHI TIẾT CÔNG VIỆC #301" in d2["reply"]
        assert any(a["url"] == "/jobs/301" for a in d2["actions"])
        # Verify queried by job_id=301
        assert cur2.executed[0][1] == (301,)

        # Turn 3: Load more ("xem thêm") -> offset 5 using preserved filters
        cur3 = _make_mock_cursor(
            fetchone_results=[{"total": 6}],
            fetchall_results=[page2_jobs],
        )
        with _patch_get_cursor(cur3):
            r3 = client.post("/api/chatbot", json={"message": "xem thêm"})
        assert r3.status_code == 200
        d3 = r3.get_json()
        assert "Backend Engineer 6" in d3["reply"]
        assert "Hiển thị kết quả 6–6" in d3["reply"]
        # Verify LIMIT 5 OFFSET 5 passed in second query
        assert cur3.executed[1][1][-2:] == [5, 5]

        # Turn 4: Reset context
        r_reset = client.post("/api/chatbot/reset")
        assert r_reset.status_code == 200
        d_reset = r_reset.get_json()
        assert d_reset["status"] == "ok"
        assert isinstance(d_reset["suggestions"], list) and len(d_reset["suggestions"]) > 0

        with client.session_transaction() as sess:
            assert "chatbot_context" not in sess


# =========================================================
# 8. Flask API Endpoints (Guest + Logged-in + Validation)
# =========================================================

class TestChatbotFlaskAPI:
    """Verify /api/chatbot, /api/chatbot/reset, and /api/chatbot/history."""

    def test_guest_can_call_chatbot_api(self, app):
        guest_client = app.test_client()
        resp = guest_client.post("/api/chatbot", json={"message": "CV của tôi đang như thế nào?"})
        assert resp.status_code == 200
        data = resp.get_json()
        assert set(data.keys()) >= {"reply", "actions", "suggestions", "timestamp"}
        assert "ĐÁNH GIÁ CV" in data["reply"]
        assert any(a["url"] == "/cv/upload" for a in data["actions"])

    def test_logged_in_user_can_call_chatbot_api_and_saves_history(self, app):
        auth_client = app.test_client()
        with auth_client.session_transaction() as sess:
            sess["user_id"] = 2
            sess["user_role"] = "student"

        with (
            patch("app.routes.chatbot.save_chat_message") as mock_save,
            patch("ai.chatbot.engine.get_user_skills", return_value=["Python"]),
            patch("ai.chatbot.engine.get_user_cvs", return_value=[]),
        ):
            resp = auth_client.post("/api/chatbot", json={"message": "lộ trình học backend"})

        assert resp.status_code == 200
        data = resp.get_json()
        assert set(data.keys()) >= {"reply", "actions", "suggestions", "timestamp"}
        assert "Backend Developer Roadmap" in data["reply"]
        assert mock_save.call_count == 2

    def test_logged_in_user_succeeds_even_if_save_chat_message_fails(self, app):
        auth_client = app.test_client()
        with auth_client.session_transaction() as sess:
            sess["user_id"] = 2
            sess["user_role"] = "student"

        with patch("app.routes.chatbot.save_chat_message", side_effect=RuntimeError("DB down")):
            resp = auth_client.post("/api/chatbot", json={"message": "CV của tôi đang như thế nào?"})

        assert resp.status_code == 200
        assert "reply" in resp.get_json()

    @pytest.mark.parametrize(
        "payload",
        [
            None,
            {},
            {"message": 12345},
            {"message": "   "},
            {"message": "a" * 501},
        ],
    )
    def test_invalid_payloads_return_400(self, app, payload):
        client = app.test_client()
        if payload is None:
            resp = client.post("/api/chatbot", data="not-json", content_type="text/plain")
        else:
            resp = client.post("/api/chatbot", json=payload)
        assert resp.status_code == 400
        assert "error" in resp.get_json()

    def test_reset_endpoint_for_guest_and_logged_in(self, app):
        guest = app.test_client()
        r1 = guest.post("/api/chatbot/reset")
        assert r1.status_code == 200
        assert r1.get_json()["status"] == "ok"

        auth = app.test_client()
        with auth.session_transaction() as sess:
            sess["user_id"] = 2
            sess["chatbot_context"] = {"last_intent": "job_search"}
        r2 = auth.post("/api/chatbot/reset")
        assert r2.status_code == 200
        with auth.session_transaction() as sess:
            assert "chatbot_context" not in sess

    def test_history_requires_login(self, app):
        guest = app.test_client()
        assert guest.get("/api/chatbot/history").status_code == 401

        auth = app.test_client()
        with auth.session_transaction() as sess:
            sess["user_id"] = 2
        with patch("app.routes.chatbot.get_chat_history", return_value=[{"message": "hi", "is_bot": False}]):
            resp = auth.get("/api/chatbot/history")
        assert resp.status_code == 200
        assert len(resp.get_json()["history"]) == 1

    def test_csrf_protection_on_chatbot_and_reset_when_enabled(self):
        from app import create_app
        from utils.security import CSRF_SESSION_KEY

        csrf_app = create_app("testing")
        csrf_app.config["WTF_CSRF_ENABLED"] = True

        with csrf_app.test_client() as client:
            # Missing CSRF token -> 400 on both endpoints
            r_chat_missing = client.post(
                "/api/chatbot",
                json={"message": "CV của tôi đang như thế nào?"},
            )
            assert r_chat_missing.status_code == 400
            assert "error" in r_chat_missing.get_json()

            r_reset_missing = client.post("/api/chatbot/reset")
            assert r_reset_missing.status_code == 400
            assert "error" in r_reset_missing.get_json()

            # Valid X-CSRFToken matching session -> 200 on both endpoints
            valid_token = "test-csrf-token-value-123456"
            with client.session_transaction() as sess:
                sess[CSRF_SESSION_KEY] = valid_token

            r_chat_ok = client.post(
                "/api/chatbot",
                json={"message": "CV của tôi đang như thế nào?"},
                headers={"X-CSRFToken": valid_token},
            )
            assert r_chat_ok.status_code == 200
            assert "reply" in r_chat_ok.get_json()

            r_reset_ok = client.post(
                "/api/chatbot/reset",
                headers={"X-CSRFToken": valid_token},
            )
            assert r_reset_ok.status_code == 200
            assert r_reset_ok.get_json()["status"] == "ok"

    def test_rate_limiting_on_chatbot_returns_429_and_resets_cleanly(self):
        from app import create_app
        from utils.security import rate_limiter

        rl_app = create_app("testing")
        # Enable rate limiter by setting TESTING=False after app creation (no DB pool needed)
        rl_app.config["TESTING"] = False
        rate_limiter.reset()

        try:
            with rl_app.test_client() as client:
                for i in range(30):
                    resp = client.post(
                        "/api/chatbot",
                        json={"message": "CV của tôi đang như thế nào?"},
                        environ_base={"REMOTE_ADDR": "198.51.100.42"},
                    )
                    assert resp.status_code == 200, f"Request {i + 1} unexpectedly failed: {resp.status_code}"

                blocked = client.post(
                    "/api/chatbot",
                    json={"message": "CV của tôi đang như thế nào?"},
                    environ_base={"REMOTE_ADDR": "198.51.100.42"},
                )
                assert blocked.status_code == 429
                assert "error" in blocked.get_json()
        finally:
            rate_limiter.reset()

        # Verify reset restored clean state for subsequent requests
        with rl_app.test_client() as client:
            after_reset = client.post(
                "/api/chatbot",
                json={"message": "CV của tôi đang như thế nào?"},
                environ_base={"REMOTE_ADDR": "198.51.100.42"},
            )
            assert after_reset.status_code == 200
        rate_limiter.reset()


# =========================================================
# 9. Frontend Template, JS XSS Safety & CSS Checks
# =========================================================

class TestFrontendAssetsContract:
    """Verify frontend chatbot template, XSS-safe JS rendering, and CSS rules."""

    def test_chatbot_template_has_reset_and_updated_suggestions(self):
        html = (PROJECT_ROOT / "templates/components/chatbot.jinja").read_text(encoding="utf-8")
        assert 'id="chatbotReset"' in html
        assert "chatbot-header-actions" in html
        assert 'data-question="Tìm việc làm Backend ở TP.HCM"' in html
        assert 'data-question="Mức lương ngành Backend bao nhiêu?"' in html
        assert 'data-question="Việc làm Thực tập / Fresher"' in html
        assert 'data-question="CV của tôi đang như thế nào?"' in html

    def test_chatbot_js_has_no_raw_innerhtml_and_wires_reset_and_actions(self):
        js = (PROJECT_ROOT / "static/js/chatbot.js").read_text(encoding="utf-8")
        assert "innerHTML" not in js
        assert "outerHTML" not in js
        assert "insertAdjacentHTML" not in js
        assert "/api/chatbot/reset" in js
        assert "chatbot-actions" in js
        assert "chatbot-action-link" in js
        assert "chatbot-bubble-text" in js
        assert "X-CSRFToken" in js
        assert 'meta[name="csrf-token"]' in js
        assert "/logout" in js
        assert "sessionStorage.removeItem" in js

    def test_chatbot_css_has_multiline_and_inline_strong_and_actions(self):
        css = (PROJECT_ROOT / "static/css/chatbot.css").read_text(encoding="utf-8")
        assert ".chatbot-bubble-text" in css
        assert "white-space: pre-line" in css
        assert ".chatbot-bubble-text strong" in css
        assert "display: inline" in css
        assert ".chatbot-header-actions" in css
        assert ".chatbot-actions" in css
        assert ".chatbot-action-link" in css
        assert '[data-theme="dark"]' in css
