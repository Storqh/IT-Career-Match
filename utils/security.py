"""
Security, sanitization, CSRF, rate limiting, and safe formatting utilities.
Implemented with Python standard library + MarkupSafe/Werkzeug to avoid extra dependencies.
"""
from __future__ import annotations

import hashlib
import hmac
import re
import secrets
import threading
import time
from collections import defaultdict, deque
from html.parser import HTMLParser
from typing import Iterable, Optional
from urllib.parse import urlparse

from flask import current_app, request, session
from markupsafe import Markup, escape
from werkzeug.utils import secure_filename


# =========================================================
# CSRF Protection
# =========================================================

CSRF_SESSION_KEY = "_csrf_token"


def generate_csrf_token() -> str:
    """Return existing session CSRF token or generate a new cryptographically random one."""
    token = session.get(CSRF_SESSION_KEY)
    if not token:
        token = secrets.token_hex(32)
        session[CSRF_SESSION_KEY] = token
    return token


def validate_csrf_request() -> bool:
    """
    Validate CSRF token on mutating requests when WTF_CSRF_ENABLED is enabled.
    Supports form field `csrf_token` and headers `X-CSRFToken` / `X-CSRF-Token`.
    """
    if not current_app.config.get("WTF_CSRF_ENABLED", True):
        return True

    session_token = session.get(CSRF_SESSION_KEY)
    if not session_token:
        return False

    submitted = (
        request.form.get("csrf_token")
        or request.headers.get("X-CSRFToken")
        or request.headers.get("X-CSRF-Token")
    )
    if not submitted or not isinstance(submitted, str):
        return False

    return hmac.compare_digest(session_token, submitted.strip())


# =========================================================
# In-Memory Sliding Window Rate Limiter
# =========================================================

class InMemoryRateLimiter:
    """Thread-safe sliding window rate limiter keyed by (scope, client_key)."""

    def __init__(self) -> None:
        self._buckets: dict[tuple[str, str], deque[float]] = defaultdict(deque)
        self._lock = threading.Lock()

    def is_allowed(self, scope: str, key: str, limit: int, window_seconds: int) -> bool:
        """Return True if request is within limit, else False."""
        try:
            if current_app.config.get("TESTING"):
                return True
        except RuntimeError:
            pass

        now = time.monotonic()
        cutoff = now - window_seconds
        bucket_key = (scope, key or "unknown")

        with self._lock:
            bucket = self._buckets[bucket_key]
            while bucket and bucket[0] <= cutoff:
                bucket.popleft()
            if len(bucket) >= limit:
                return False
            bucket.append(now)
            return True

    def reset(self) -> None:
        """Clear all rate-limit buckets (useful in tests)."""
        with self._lock:
            self._buckets.clear()


rate_limiter = InMemoryRateLimiter()


def get_client_ip() -> str:
    """Return best-effort client IP address for rate limiting."""
    forwarded = request.headers.get("X-Forwarded-For", "").split(",")[0].strip()
    return forwarded or request.remote_addr or "unknown"


# =========================================================
# HTML Sanitization & Safe Markdown Rendering
# =========================================================

ALLOWED_HTML_TAGS = {
    "p", "br", "ul", "ol", "li", "strong", "b", "em", "i", "u",
    "h4", "h5", "h6", "span", "div", "blockquote", "code", "pre", "a",
}
VOID_HTML_TAGS = {"br"}
STRIP_WITH_CONTENT_TAGS = {"script", "style", "iframe", "object", "embed", "svg"}


def is_safe_http_url(url: str) -> bool:
    """Return True if URL is empty or uses http/https with a valid host."""
    if not url:
        return True
    candidate = url.strip()
    if not candidate:
        return True
    try:
        parsed = urlparse(candidate)
    except ValueError:
        return False
    return parsed.scheme.lower() in {"http", "https"} and bool(parsed.netloc)


class _SafeHTMLSanitizer(HTMLParser):
    """Allowlist-based HTML sanitizer that drops dangerous tags and attributes."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.parts: list[str] = []
        self._skip_depth = 0
        self._open_tags: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, Optional[str]]]) -> None:
        tag_lower = tag.lower()
        if tag_lower in STRIP_WITH_CONTENT_TAGS:
            self._skip_depth += 1
            return
        if self._skip_depth > 0 or tag_lower not in ALLOWED_HTML_TAGS:
            return

        rendered_attrs: list[str] = []
        if tag_lower == "a":
            href = ""
            for k, v in attrs:
                if k.lower() == "href" and v and is_safe_http_url(v):
                    href = v.strip()
                    break
            if href:
                rendered_attrs.append(f'href="{escape(href)}"')
                rendered_attrs.append('target="_blank"')
                rendered_attrs.append('rel="noopener noreferrer"')

        attr_str = (" " + " ".join(rendered_attrs)) if rendered_attrs else ""
        self.parts.append(f"<{tag_lower}{attr_str}>")
        if tag_lower not in VOID_HTML_TAGS:
            self._open_tags.append(tag_lower)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, Optional[str]]]) -> None:
        tag_lower = tag.lower()
        if self._skip_depth > 0:
            return
        if tag_lower in VOID_HTML_TAGS:
            self.parts.append(f"<{tag_lower}>")

    def handle_endtag(self, tag: str) -> None:
        tag_lower = tag.lower()
        if tag_lower in STRIP_WITH_CONTENT_TAGS:
            if self._skip_depth > 0:
                self._skip_depth -= 1
            return
        if self._skip_depth > 0 or tag_lower not in ALLOWED_HTML_TAGS or tag_lower in VOID_HTML_TAGS:
            return
        if tag_lower in self._open_tags:
            while self._open_tags:
                top = self._open_tags.pop()
                self.parts.append(f"</{top}>")
                if top == tag_lower:
                    break

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0:
            self.parts.append(str(escape(data)))

    def handle_entityref(self, name: str) -> None:
        if self._skip_depth == 0:
            self.parts.append(f"&{name};")

    def handle_charref(self, name: str) -> None:
        if self._skip_depth == 0:
            self.parts.append(f"&#{name};")

    def get_html(self) -> str:
        while self._open_tags:
            self.parts.append(f"</{self._open_tags.pop()}>")
        return "".join(self.parts)


def sanitize_html(value: Optional[str]) -> Markup:
    """Sanitize untrusted HTML string into safe Markup."""
    if not value:
        return Markup("")
    parser = _SafeHTMLSanitizer()
    parser.feed(str(value))
    parser.close()
    return Markup(parser.get_html())


_BOLD_PATTERN = re.compile(r"\*\*(.+?)\*\*")


def render_safe_markdown(text: Optional[str]) -> Markup:
    """Escape HTML first, then render **bold** and newlines safely."""
    if not text:
        return Markup("")
    escaped = str(escape(str(text)))
    rendered = _BOLD_PATTERN.sub(r"<strong>\1</strong>", escaped)
    rendered = rendered.replace("\r\n", "\n").replace("\n", "<br>")
    return Markup(rendered)


# =========================================================
# CSV, Password Fingerprint & Upload Helpers
# =========================================================

_CSV_FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")


def sanitize_csv_cell(value: object) -> object:
    """Neutralize spreadsheet formula injection in CSV string cells."""
    if not isinstance(value, str) or not value:
        return value
    if value[0] in _CSV_FORMULA_PREFIXES:
        return "'" + value
    return value


def password_fingerprint(password_hash: str, secret_key: str) -> str:
    """Derive a keyed digest of password_hash so reset tokens never expose the raw hash."""
    digest = hmac.new(
        secret_key.encode("utf-8"),
        password_hash.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()
    return digest[:24]


def safe_upload_filename(original_name: str, allowed_extensions: Iterable[str]) -> tuple[str, str]:
    """
    Build a safe stored filename that preserves the validated extension even for
    pure non-ASCII Unicode filenames (e.g. 'Đề.pdf' -> 'e.pdf' or 'Đ.pdf' -> 'cv.pdf').
    Returns (display_filename, extension_with_dot).
    """
    allowed = {ext.lower().lstrip(".") for ext in allowed_extensions}
    ext = ""
    stem_raw = original_name or ""
    if "." in stem_raw:
        base, raw_ext = stem_raw.rsplit(".", 1)
        if raw_ext.lower() in allowed:
            ext = "." + raw_ext.lower()
            stem_raw = base

    safe_stem = secure_filename(stem_raw)
    if not safe_stem:
        safe_stem = "cv"
    return f"{safe_stem}{ext}", ext
