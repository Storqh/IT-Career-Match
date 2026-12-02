"""Regression tests for QA security, validation, AI loading, and error-handling fixes."""
import base64
from unittest.mock import patch

from app import create_app
from utils.email_utils import _html_to_text
from utils.security import (
    is_safe_http_url,
    password_fingerprint,
    render_safe_markdown,
    safe_upload_filename,
    sanitize_csv_cell,
    sanitize_html,
)


class TestSecurityHelpers:
    """Verify security helper functions."""

    def test_sanitize_html_strips_scripts_and_events(self):
        dirty = '<p onclick="alert(1)">Hello</p><script>evil()</script><a href="javascript:alert(2)">Bad</a><a href="https://example.com">Good</a>'
        cleaned = str(sanitize_html(dirty))
        assert "<script" not in cleaned
        assert "onclick" not in cleaned
        assert "javascript:" not in cleaned
        assert "<p>Hello</p>" in cleaned
        assert 'href="https://example.com"' in cleaned
        assert 'rel="noopener noreferrer"' in cleaned

    def test_render_safe_markdown_escapes_html(self):
        rendered = str(render_safe_markdown("Hello **World**\n<script>alert(1)</script>"))
        assert "<strong>World</strong>" in rendered
        assert "<br>" in rendered
        assert "<script>" not in rendered
        assert "&lt;script&gt;" in rendered

    def test_sanitize_csv_cell(self):
        assert sanitize_csv_cell("=CMD()") == "'=CMD()"
        assert sanitize_csv_cell("+1+1") == "'+1+1"
        assert sanitize_csv_cell("-2+3") == "'-2+3"
        assert sanitize_csv_cell("@SUM(A1)") == "'@SUM(A1)"
        assert sanitize_csv_cell("normal@example.com") == "normal@example.com"

    def test_safe_upload_filename_vietnamese(self):
        fname, ext = safe_upload_filename("Đề_tài.pdf", {"pdf", "docx"})
        assert ext == ".pdf"
        assert fname.endswith(".pdf")
        fname2, ext2 = safe_upload_filename("Đ.pdf", {"pdf", "docx"})
        assert fname2 == "cv.pdf"
        assert ext2 == ".pdf"

    def test_is_safe_http_url(self):
        assert is_safe_http_url("") is True
        assert is_safe_http_url("https://github.com/test") is True
        assert is_safe_http_url("http://example.com") is True
        assert is_safe_http_url("javascript:alert(1)") is False
        assert is_safe_http_url("data:text/html,hi") is False

    def test_password_fingerprint_hides_bcrypt_hash(self):
        bcrypt_hash = "$2b$12$FAKEBCRYPTHASHVALUE1234567890"
        fp = password_fingerprint(bcrypt_hash, "test-secret")
        assert "$2b$" not in fp
        assert len(fp) == 24
        assert fp == password_fingerprint(bcrypt_hash, "test-secret")
        assert fp != password_fingerprint(bcrypt_hash, "other-secret")

    def test_html_to_text_unescapes_entities(self):
        assert _html_to_text("<p>A &amp; B &lt;tag&gt;</p>") == "A & B <tag>"


class TestAppHardening:
    """Verify Flask app-level CSRF, headers, error handlers, and route validations."""

    def test_security_headers_and_403_handler(self):
        test_app = create_app("testing")
        with test_app.test_client() as client:
            res = client.get("/health")
            assert res.status_code == 200
            assert res.headers.get("X-Content-Type-Options") == "nosniff"
            assert res.headers.get("X-Frame-Options") == "SAMEORIGIN"
            assert "Content-Security-Policy" in res.headers

            # Student accessing /admin/ renders styled 403 page
            with client.session_transaction() as sess:
                sess["user_id"] = 2
                sess["user_role"] = "student"
            res403 = client.get("/admin/")
            assert res403.status_code == 403
            assert "Không có quyền truy cập" in res403.get_data(as_text=True)

    def test_csrf_blocks_missing_token_when_enabled(self):
        test_app = create_app("testing")
        test_app.config["WTF_CSRF_ENABLED"] = True
        with test_app.test_client() as client:
            res = client.post("/login", data={"email": "a@b.com", "password": "password123"})
            assert res.status_code == 400

            with client.session_transaction() as sess:
                sess["user_id"] = 1
            res_api = client.post("/api/chatbot", json={"message": "hello"})
            assert res_api.status_code == 400

    def test_logout_requires_post(self):
        test_app = create_app("testing")
        with test_app.test_client() as client:
            assert client.get("/logout").status_code == 405
            assert client.post("/logout").status_code == 302

    def test_chatbot_rejects_malformed_payloads(self):
        test_app = create_app("testing")
        with test_app.test_client() as client:
            with client.session_transaction() as sess:
                sess["user_id"] = 1

            assert client.post("/api/chatbot", data={"message": "hi"}).status_code == 400
            assert client.post("/api/chatbot", json={"message": None}).status_code == 400
            assert client.post("/api/chatbot", json={"message": 123}).status_code == 400
            assert client.post("/api/chatbot", json={"message": "   "}).status_code == 400

    def test_recommender_loads_career_classifier(self):
        import ai.recommender as rec
        rec._models_loaded = False
        rec._career_classifier = None
        rec._load_models()
        clf = rec._get_career_classifier()
        assert clf is not None
        assert clf.is_fitted is True

    @patch("app.routes.jobs.get_job_by_id", return_value=None)
    def test_favourite_missing_job_returns_404(self, _mock_get_job):
        test_app = create_app("testing")
        with test_app.test_client() as client:
            with client.session_transaction() as sess:
                sess["user_id"] = 1
            res = client.post("/jobs/999999/favourite")
            assert res.status_code == 404

    def test_reset_token_does_not_leak_hash(self):
        from itsdangerous import URLSafeTimedSerializer
        s = URLSafeTimedSerializer("secret")
        fp = password_fingerprint("$2b$12$FAKEHASH", "secret")
        tok = s.dumps({"email": "u@example.com", "pwd_fp": fp}, salt="password-reset")
        b64 = tok.split(".")[0]
        b64 += "=" * (-len(b64) % 4)
        raw_payload = base64.urlsafe_b64decode(b64).decode("utf-8")
        assert "$2b$" not in raw_payload
