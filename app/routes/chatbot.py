"""
Chatbot routes - Job search & career Q&A chatbot API endpoints
"""
from datetime import datetime, timezone
from functools import wraps
from flask import Blueprint, request, jsonify, session

from ai.chatbot.engine import get_bot_response, get_suggestions
from ai.chatbot_engine import DEFAULT_SUGGESTIONS
from database.database import save_chat_message, get_chat_history
from utils.security import rate_limiter, get_client_ip

chatbot_bp = Blueprint("chatbot", __name__)


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            return jsonify({"error": "Unauthorized"}), 401
        return f(*args, **kwargs)
    return decorated_function


@chatbot_bp.route("/chatbot", methods=["POST"])
def chatbot_api():
    """Chatbot API endpoint (supports both guests and logged-in users)."""
    if not rate_limiter.is_allowed("chatbot", get_client_ip(), limit=30, window_seconds=60):
        return jsonify({"error": "Bạn gửi tin nhắn quá nhanh. Vui lòng thử lại sau ít phút."}), 429

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or "message" not in data:
        return jsonify({"error": "Dữ liệu không hợp lệ."}), 400

    raw_message = data.get("message")
    if not isinstance(raw_message, str):
        return jsonify({"error": "Tin nhắn phải là chuỗi văn bản."}), 400

    user_message = raw_message.strip()
    if not user_message:
        return jsonify({"error": "Vui lòng nhập câu hỏi."}), 400

    if len(user_message) > 500:
        return jsonify({"error": "Câu hỏi không được vượt quá 500 ký tự."}), 400

    user_id = session.get("user_id")
    context = session.get("chatbot_context") or {}

    result, updated_context = get_bot_response(
        user_message=user_message,
        user_id=user_id,
        context=context,
    )

    session["chatbot_context"] = updated_context
    session.modified = True

    reply = result.get("reply", "")

    if user_id:
        try:
            save_chat_message(user_id, user_message, is_bot=False)
            save_chat_message(user_id, reply, is_bot=True)
        except Exception:
            pass

    return jsonify({
        "reply": reply,
        "actions": result.get("actions", []),
        "suggestions": result.get("suggestions", DEFAULT_SUGGESTIONS),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    })


@chatbot_bp.route("/chatbot/reset", methods=["POST"])
def chatbot_reset_api():
    """Reset chatbot conversation context in session."""
    session.pop("chatbot_context", None)
    session.modified = True
    return jsonify({
        "status": "ok",
        "suggestions": DEFAULT_SUGGESTIONS,
    })


@chatbot_bp.route("/chatbot/suggestions")
def chatbot_suggestions():
    """Get suggested questions for chatbot."""
    suggestions = get_suggestions()
    return jsonify({"suggestions": suggestions})


@chatbot_bp.route("/chatbot/history")
@login_required
def chatbot_history():
    """Get chat history for current user (last 50 messages)."""
    user_id = session["user_id"]
    history = get_chat_history(user_id, limit=50)
    return jsonify({"history": history})
