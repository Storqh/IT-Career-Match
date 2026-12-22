"""
Chatbot Engine - Rule-based chatbot with externalized knowledge base
Loads knowledge from JSON file, provides Vietnamese diacritic normalization,
keyword matching, context-aware responses, and delegates structured responses
to the PostgreSQL job-search & Q&A router.
"""
import json
import re
from pathlib import Path
from typing import List, Dict, Optional, Tuple

from database.database import save_chat_message, get_user_skills, get_user_cvs


# =========================================================
# Vietnamese Text Normalization
# =========================================================

VIETNAMESE_CHAR_MAP = {
    'à': 'a', 'á': 'a', 'ả': 'a', 'ã': 'a', 'ạ': 'a',
    'ă': 'a', 'ằ': 'a', 'ắ': 'a', 'ẳ': 'a', 'ẵ': 'a', 'ặ': 'a',
    'â': 'a', 'ầ': 'a', 'ấ': 'a', 'ẩ': 'a', 'ẫ': 'a', 'ậ': 'a',
    'đ': 'd',
    'è': 'e', 'é': 'e', 'ẻ': 'e', 'ẽ': 'e', 'ẹ': 'e',
    'ê': 'e', 'ề': 'e', 'ế': 'e', 'ể': 'e', 'ễ': 'e', 'ệ': 'e',
    'ì': 'i', 'í': 'i', 'ỉ': 'i', 'ĩ': 'i', 'ị': 'i',
    'ò': 'o', 'ó': 'o', 'ỏ': 'o', 'õ': 'o', 'ọ': 'o',
    'ô': 'o', 'ồ': 'o', 'ố': 'o', 'ổ': 'o', 'ỗ': 'o', 'ộ': 'o',
    'ơ': 'o', 'ờ': 'o', 'ớ': 'o', 'ở': 'o', 'ỡ': 'o', 'ợ': 'o',
    'ù': 'u', 'ú': 'u', 'ủ': 'u', 'ũ': 'u', 'ụ': 'u',
    'ư': 'u', 'ừ': 'u', 'ứ': 'u', 'ử': 'u', 'ữ': 'u', 'ự': 'u',
    'ỳ': 'y', 'ý': 'y', 'ỷ': 'y', 'ỹ': 'y', 'ỵ': 'y',
    # Uppercase
    'À': 'A', 'Á': 'A', 'Ả': 'A', 'Ã': 'A', 'Ạ': 'A',
    'Ă': 'A', 'Ằ': 'A', 'Ắ': 'A', 'Ẳ': 'A', 'Ẵ': 'A', 'Ặ': 'A',
    'Â': 'A', 'Ầ': 'A', 'Ấ': 'A', 'Ẩ': 'A', 'Ẫ': 'A', 'Ậ': 'A',
    'Đ': 'D',
    'È': 'E', 'É': 'E', 'Ẻ': 'E', 'Ẽ': 'E', 'Ẹ': 'E',
    'Ê': 'E', 'Ề': 'E', 'Ế': 'E', 'Ể': 'E', 'Ễ': 'E', 'Ệ': 'E',
    'Ì': 'I', 'Í': 'I', 'Ỉ': 'I', 'Ĩ': 'I', 'Ị': 'I',
    'Ò': 'O', 'Ó': 'O', 'Ỏ': 'O', 'Õ': 'O', 'Ọ': 'O',
    'Ô': 'O', 'Ồ': 'O', 'Ố': 'O', 'Ổ': 'O', 'Ỗ': 'O', 'Ộ': 'O',
    'Ơ': 'O', 'Ờ': 'O', 'Ớ': 'O', 'Ở': 'O', 'Ỡ': 'O', 'Ợ': 'O',
    'Ù': 'U', 'Ú': 'U', 'Ủ': 'U', 'Ũ': 'U', 'Ụ': 'U',
    'Ư': 'U', 'Ừ': 'U', 'Ứ': 'U', 'Ử': 'U', 'Ữ': 'U', 'Ự': 'U',
    'Ỳ': 'Y', 'Ý': 'Y', 'Ỷ': 'Y', 'Ỹ': 'Y', 'Ỵ': 'Y',
}


def normalize_vietnamese(text: str) -> str:
    """
    Normalize Vietnamese text by removing diacritics.
    'tiếng việt' -> 'tieng viet'
    """
    result = []
    for char in text:
        result.append(VIETNAMESE_CHAR_MAP.get(char, char))
    return ''.join(result)


def normalize_text(text: str) -> str:
    """
    Full text normalization: lowercase, remove diacritics, extra spaces.
    """
    text = text.lower().strip()
    text = normalize_vietnamese(text)
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    return text


# =========================================================
# Knowledge Base Loading
# =========================================================

_KNOWLEDGE_BASE: List[Dict] = []
_KNOWLEDGE_BASE_NORMALIZED: List[Dict] = []


def load_knowledge_base() -> List[Dict]:
    """Load knowledge base from JSON file."""
    global _KNOWLEDGE_BASE, _KNOWLEDGE_BASE_NORMALIZED

    if _KNOWLEDGE_BASE:
        return _KNOWLEDGE_BASE

    kb_path = Path(__file__).parent / "knowledge_base.json"

    try:
        with open(kb_path, 'r', encoding='utf-8') as f:
            _KNOWLEDGE_BASE = json.load(f)

        # Pre-normalize keywords for faster matching
        for item in _KNOWLEDGE_BASE:
            normalized_keywords = [normalize_text(kw) for kw in item.get("keywords", [])]
            item["_normalized_keywords"] = normalized_keywords

        _KNOWLEDGE_BASE_NORMALIZED = _KNOWLEDGE_BASE
        print(f"[Chatbot] Loaded {len(_KNOWLEDGE_BASE)} knowledge entries")

    except FileNotFoundError:
        print(f"[Chatbot] WARNING: Knowledge base not found at {kb_path}")
        _KNOWLEDGE_BASE = []
    except json.JSONDecodeError as e:
        print(f"[Chatbot] ERROR: Invalid JSON in knowledge base: {e}")
        _KNOWLEDGE_BASE = []

    return _KNOWLEDGE_BASE


def reload_knowledge_base():
    """Force reload knowledge base (useful for development)."""
    global _KNOWLEDGE_BASE, _KNOWLEDGE_BASE_NORMALIZED
    _KNOWLEDGE_BASE = []
    _KNOWLEDGE_BASE_NORMALIZED = []
    return load_knowledge_base()


# =========================================================
# Matching Logic
# =========================================================

def _contains_whole_phrase(text: str, phrase: str) -> bool:
    """Check if phrase appears in text on word boundaries."""
    if not phrase:
        return False
    pattern = r"(?<!\w)" + re.escape(phrase) + r"(?!\w)"
    return bool(re.search(pattern, text))


def _calculate_match_details(user_msg_normalized: str, keywords: List[str]) -> Tuple[float, int]:
    """
    Calculate (best_score, best_specificity) between normalized user message
    and normalized keywords.
    - Full keyword match on word boundary -> score 1.0, specificity = len(kw)
    - Partial match for multi-word keywords -> checks each word on word boundary (\b)
      so e.g. 'viec lam backend' does not falsely match 'back end cv'.
    """
    if not keywords:
        return 0.0, 0

    best_score = 0.0
    best_specificity = 0

    for kw in keywords:
        if not kw:
            continue
        if _contains_whole_phrase(user_msg_normalized, kw):
            score = 1.0
            specificity = len(kw)
            if (score, specificity) > (best_score, best_specificity):
                best_score = score
                best_specificity = specificity
        else:
            kw_words = kw.split()
            if len(kw_words) > 1:
                matched_words = [
                    w for w in kw_words
                    if _contains_whole_phrase(user_msg_normalized, w)
                ]
                if matched_words:
                    partial_score = (len(matched_words) / len(kw_words)) * 0.5
                    specificity = sum(len(w) for w in matched_words)
                    if (partial_score, specificity) > (best_score, best_specificity):
                        best_score = partial_score
                        best_specificity = specificity

    return best_score, best_specificity


def calculate_match_score(user_msg_normalized: str, keywords: List[str]) -> float:
    """
    Calculate match score between user message and keywords.
    Returns 0-1 score: 1.0 if any keyword fully matches, proportional for partial.
    """
    score, _ = _calculate_match_details(user_msg_normalized, keywords)
    return score


def find_best_match(user_message: str, threshold: float = 0.3) -> Optional[Dict]:
    """
    Find best matching knowledge entry for user message.
    Returns the entry with highest score above threshold, breaking ties in favor
    of the longest/most-specific matched keyword.
    """
    kb = load_knowledge_base()
    if not kb:
        return None

    user_normalized = normalize_text(user_message)

    best_match = None
    best_score = 0.0
    best_specificity = 0

    for entry in kb:
        score, specificity = _calculate_match_details(
            user_normalized,
            entry.get("_normalized_keywords", [])
        )
        if score >= threshold and (score, specificity) > (best_score, best_specificity):
            best_score = score
            best_specificity = specificity
            best_match = entry

    return best_match


# =========================================================
# Context-Aware Responses
# =========================================================

def get_contextual_reply(user_id: int, user_message: str, base_reply: str) -> str:
    """
    Enhance reply with user context (skills, CV, recent activity).
    Handles both List[str] and List[Dict] from get_user_skills / extracted_skills.
    """
    try:
        # Get user skills (returns List[str] in database.database, also support List[Dict])
        skills = get_user_skills(user_id)
        skill_names: List[str] = []
        if skills:
            for s in skills:
                if isinstance(s, str) and s.strip():
                    skill_names.append(s.strip())
                elif isinstance(s, dict) and s.get("skill_name"):
                    skill_names.append(str(s["skill_name"]).strip())

        # Get latest CV
        cvs = get_user_cvs(user_id)
        latest_cv_skills: List[str] = []
        if cvs:
            raw_cv_skills = cvs[0].get("extracted_skills") or []
            for s in raw_cv_skills:
                if isinstance(s, str) and s.strip():
                    latest_cv_skills.append(s.strip())
                elif isinstance(s, dict) and s.get("skill_name"):
                    latest_cv_skills.append(str(s["skill_name"]).strip())

        all_user_skills = list(set(skill_names + latest_cv_skills))

        # Add personalized suggestions based on skills
        if all_user_skills:
            skill_hints = []
            skill_lower = [s.lower() for s in all_user_skills]

            if any(s in skill_lower for s in ["react", "vue", "angular", "frontend", "javascript", "typescript"]):
                skill_hints.append("frontend")
            if any(s in skill_lower for s in ["node", "python", "java", "go", "backend", "api", "database", "sql"]):
                skill_hints.append("backend")
            if any(s in skill_lower for s in ["docker", "kubernetes", "aws", "azure", "gcp", "ci/cd", "terraform"]):
                skill_hints.append("devops")
            if any(s in skill_lower for s in ["machine learning", "tensorflow", "pytorch", "pandas", "data"]):
                skill_hints.append("data/ai")

            if skill_hints:
                base_reply += f"\n\n💡 **Dựa trên kỹ năng của bạn ({', '.join(skill_hints)})**, bạn có thể quan tâm:\n"
                if "frontend" in skill_hints:
                    base_reply += "• Roadmap Frontend, React/Next.js advanced, Performance optimization\n"
                if "backend" in skill_hints:
                    base_reply += "• System Design, Microservices, Database optimization\n"
                if "devops" in skill_hints:
                    base_reply += "• Kubernetes deep dive, GitOps, Platform Engineering\n"
                if "data/ai" in skill_hints:
                    base_reply += "• MLOps, LLM/RAG applications, Vector databases\n"

    except Exception as e:
        print(f"[Chatbot] Context error: {e}")

    return base_reply


def build_knowledge_response(
    match: Dict,
    user_message: str,
    user_id: Optional[int] = None,
) -> Dict:
    """
    Format a matched knowledge base entry into a structured chatbot response dict
    containing 'reply', 'actions', and 'suggestions'.
    """
    reply = match["reply"]

    if user_id:
        reply = get_contextual_reply(user_id, user_message, reply)

    # Gather follow-up suggestions from existing KB entries
    follow_ups = match.get("follow_up", [])
    kb = load_knowledge_base()
    follow_up_texts: List[str] = []
    if follow_ups:
        for fu_id in follow_ups[:3]:
            for entry in kb:
                if entry["id"] == fu_id:
                    label = entry["keywords"][0].title() if entry.get("keywords") else fu_id
                    follow_up_texts.append(label)
                    break

        if follow_up_texts:
            reply += f"\n\n💬 **Gợi ý tiếp:** {', '.join(follow_up_texts)}"

    category = match.get("category", "general")
    if category == "cv":
        actions = [
            {"label": "📄 Tải CV & Phân tích bằng AI", "url": "/cv/upload"},
            {"label": "🔎 Tìm việc làm IT đang tuyển", "url": "/jobs/"},
        ]
    elif category in ("career_path", "learning", "portfolio", "tech_trends"):
        actions = [
            {"label": "🔎 Xem việc làm IT đang tuyển", "url": "/jobs/"},
            {"label": "📄 Phân tích CV trên web", "url": "/cv/upload"},
        ]
    else:
        actions = [
            {"label": "🔎 Xem các vị trí đang tuyển", "url": "/jobs/"},
        ]

    suggestions = list(follow_up_texts)
    default_extras = [
        "Tìm việc làm IT đang tuyển",
        "Việc làm Thực tập / Fresher",
        "Đánh giá CV của tôi",
        "Cách viết CV IT",
    ]
    for s in default_extras:
        if len(suggestions) >= 4:
            break
        if s.lower() not in {x.lower() for x in suggestions}:
            suggestions.append(s)

    return {
        "reply": reply,
        "actions": actions,
        "suggestions": suggestions[:4],
    }


# =========================================================
# Public API
# =========================================================

def get_bot_response(
    user_message: str,
    user_id: Optional[int] = None,
    context: Optional[Dict] = None,
) -> Tuple[Dict, Dict]:
    """
    Main structured entry point: returns (result_dict, updated_context) where
    result_dict contains 'reply', 'actions', and 'suggestions'.
    """
    ctx = dict(context) if isinstance(context, dict) else {}

    if not user_message or not user_message.strip():
        from ai.chatbot_engine import DEFAULT_SUGGESTIONS
        return {
            "reply": "Bạn chưa nhập tin nhắn. Hãy hỏi tôi về CV, tìm việc, phỏng vấn, hoặc lộ trình học tập nhé!",
            "actions": [],
            "suggestions": DEFAULT_SUGGESTIONS,
        }, ctx

    from ai.chatbot_engine import generate_chatbot_response
    result, updated_context = generate_chatbot_response(
        message=user_message,
        user_id=user_id,
        context=ctx,
    )

    return {
        "reply": result.get("reply", ""),
        "actions": result.get("actions", []),
        "suggestions": result.get("suggestions", []),
    }, updated_context


def get_bot_reply(user_message: str, user_id: int = None) -> str:
    """
    Backward-compatible entry point returning only the reply text.
    """
    result, _ = get_bot_response(user_message, user_id=user_id)
    return result["reply"]


def get_suggestions() -> List[str]:
    """Get suggested questions for chatbot UI."""
    kb = load_knowledge_base()

    suggestions = []
    for entry in kb:
        if entry["keywords"]:
            # Use first keyword as suggestion
            suggestions.append(entry["keywords"][0].title())

    # Return unique suggestions, limited
    seen = set()
    unique = []
    for s in suggestions:
        if s.lower() not in seen:
            seen.add(s.lower())
            unique.append(s)

    return unique[:10]


def get_categories() -> List[str]:
    """Get available knowledge categories."""
    kb = load_knowledge_base()
    categories = list(set(entry.get("category", "general") for entry in kb))
    return sorted(categories)


def search_knowledge(query: str, limit: int = 5) -> List[Dict]:
    """Search knowledge base entries by query."""
    kb = load_knowledge_base()
    query_norm = normalize_text(query)

    results = []
    for entry in kb:
        score, specificity = _calculate_match_details(
            query_norm,
            entry.get("_normalized_keywords", [])
        )
        if score > 0:
            results.append({
                "id": entry["id"],
                "category": entry.get("category", "general"),
                "keywords": entry["keywords"][:3],
                "score": score,
                "_specificity": specificity,
            })

    results.sort(key=lambda x: (x["score"], x["_specificity"]), reverse=True)
    for item in results:
        item.pop("_specificity", None)
    return results[:limit]


# =========================================================
# Initialize on import
# =========================================================

load_knowledge_base()


if __name__ == "__main__":
    # Test
    print("=== Chatbot Engine Test ===\n")

    test_messages = [
        "viet cv frontend",
        "học backend roadmap",
        "lộ trình học Machine Learning",
        "phỏng vấn system design",
        "đàm phán lương",
        "xyz abc"
    ]

    for msg in test_messages:
        print(f"User: {msg}")
        reply = get_bot_reply(msg)
        print(f"Bot: {reply[:200]}...\n")

    print("=== Suggestions ===")
    print(get_suggestions())

    print("\n=== Categories ===")
    print(get_categories())
