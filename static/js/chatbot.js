document.addEventListener("DOMContentLoaded", () => {
    const STORAGE_KEY = "it_career_match_chatbot_state_v1";

    function clearStoredState() {
        try {
            sessionStorage.removeItem(STORAGE_KEY);
        } catch (err) {
            // Bỏ qua lỗi nếu trình duyệt chặn sessionStorage
        }
    }

    function getCsrfToken() {
        const token = document
            .querySelector('meta[name="csrf-token"]')
            ?.getAttribute("content");
        return typeof token === "string" ? token.trim() : "";
    }

    // Clear persisted chat history on logout so it is not leaked to the next user in the same tab
    document.addEventListener("submit", event => {
        const submittedForm = event.target;
        if (!(submittedForm instanceof HTMLFormElement)) return;

        const actionUrl =
            submittedForm.getAttribute("action") || submittedForm.action || "";
        if (!actionUrl) return;

        let isLogout = false;
        try {
            const parsed = new URL(actionUrl, window.location.origin);
            isLogout = parsed.pathname.endsWith("/logout");
        } catch (err) {
            isLogout = String(actionUrl).endsWith("/logout");
        }

        if (isLogout) {
            clearStoredState();
        }
    });

    const toggle = document.getElementById("chatbotToggle");
    const close = document.getElementById("chatbotClose");
    const resetButton = document.getElementById("chatbotReset");
    const windowEl = document.getElementById("chatbotWindow");
    const messages = document.getElementById("chatbotMessages");
    const form = document.getElementById("chatbotForm");
    const input = document.getElementById("chatbotInput");
    const sendButton = document.getElementById("chatbotSend");
    const suggestions = document.getElementById("chatbotSuggestions");

    if (
        !toggle || !close || !windowEl ||
        !messages || !form || !input || !sendButton
    ) {
        return;
    }

    const initialMessageNodes = Array.from(messages.children).map(node =>
        node.cloneNode(true)
    );
    const initialSuggestionNodes = suggestions
        ? Array.from(suggestions.children).map(node => node.cloneNode(true))
        : [];

    let busy = false;
    let historyItems = [];
    let currentSuggestions = null;

    function restoreInitialMessages() {
        messages.replaceChildren(
            ...initialMessageNodes.map(node => node.cloneNode(true))
        );
    }

    function restoreInitialSuggestions() {
        if (!suggestions) return;
        suggestions.replaceChildren(
            ...initialSuggestionNodes.map(node => node.cloneNode(true))
        );
    }

    function isSafeUrl(url) {
        if (typeof url !== "string") return false;
        const trimmed = url.trim();
        if (!trimmed) return false;
        if (trimmed.startsWith("/") && !trimmed.startsWith("//")) {
            return true;
        }
        try {
            const parsed = new URL(trimmed, window.location.origin);
            return parsed.protocol === "http:" || parsed.protocol === "https:";
        } catch (err) {
            return false;
        }
    }

    function appendFormattedText(container, text) {
        const content = String(text ?? "");
        const boldPattern = /\*\*([^*\n]+)\*\*/g;
        let lastIndex = 0;
        let match;

        while ((match = boldPattern.exec(content)) !== null) {
            if (match.index > lastIndex) {
                container.appendChild(
                    document.createTextNode(content.slice(lastIndex, match.index))
                );
            }

            const strong = document.createElement("strong");
            strong.textContent = match[1];
            container.appendChild(strong);

            lastIndex = boldPattern.lastIndex;
        }

        if (lastIndex < content.length) {
            container.appendChild(
                document.createTextNode(content.slice(lastIndex))
            );
        }
    }

    function saveState() {
        try {
            sessionStorage.setItem(
                STORAGE_KEY,
                JSON.stringify({
                    open: !windowEl.hidden,
                    history: historyItems.slice(-30),
                    suggestions: currentSuggestions
                })
            );
        } catch (err) {
            // Bỏ qua lỗi nếu trình duyệt chặn sessionStorage
        }
    }

    function restoreState() {
        try {
            const raw = sessionStorage.getItem(STORAGE_KEY);
            if (!raw) return;

            const parsed = JSON.parse(raw);
            if (!parsed || typeof parsed !== "object") return;

            if (Array.isArray(parsed.history) && parsed.history.length > 0) {
                const validHistory = parsed.history.filter(
                    entry =>
                        entry &&
                        typeof entry === "object" &&
                        typeof entry.text === "string" &&
                        (entry.role === "bot" || entry.role === "user")
                );

                if (validHistory.length > 0) {
                    historyItems = validHistory;
                    restoreInitialMessages();
                    for (const entry of historyItems) {
                        renderMessageDOM(
                            entry.text,
                            entry.role,
                            Array.isArray(entry.actions) ? entry.actions : []
                        );
                    }
                }
            }

            if (Array.isArray(parsed.suggestions) && parsed.suggestions.length > 0) {
                currentSuggestions = parsed.suggestions;
                renderSuggestions(parsed.suggestions);
            }

            if (parsed.open) {
                setOpen(true, false);
            }
        } catch (err) {
            // Bỏ qua lỗi khôi phục
        }
    }

    function setOpen(open, shouldSave = true) {
        windowEl.hidden = !open;
        toggle.setAttribute("aria-expanded", String(open));
        toggle.setAttribute(
            "aria-label",
            open ? "Đóng trợ lý hướng nghiệp" : "Mở trợ lý hướng nghiệp"
        );

        if (open) {
            input.focus();
            scrollToBottom();
        }

        if (shouldSave) {
            saveState();
        }
    }

    toggle.addEventListener("click", () => {
        setOpen(windowEl.hidden);
    });

    close.addEventListener("click", () => setOpen(false));

    resetButton?.addEventListener("click", async () => {
        if (busy) return;

        busy = true;
        input.disabled = true;
        sendButton.disabled = true;
        resetButton.disabled = true;

        try {
            const headers = {};
            const csrfToken = getCsrfToken();
            if (csrfToken) {
                headers["X-CSRFToken"] = csrfToken;
            }

            const response = await fetch("/api/chatbot/reset", {
                method: "POST",
                headers,
                credentials: "same-origin"
            });

            if (!response.ok) {
                let data = null;
                try {
                    data = await response.json();
                } catch (parseErr) {
                    data = null;
                }

                const errorMessage =
                    data && typeof data.error === "string" && data.error.trim()
                        ? data.error.trim()
                        : "Không thể làm mới cuộc trò chuyện. Vui lòng thử lại sau.";
                console.error("Chatbot reset failed:", response.status, errorMessage);
                renderMessageDOM(errorMessage, "bot");
                window.ICMToast?.(errorMessage, "error");
                return;
            }

            historyItems = [];
            currentSuggestions = null;
            restoreInitialMessages();
            restoreInitialSuggestions();
            clearStoredState();
        } catch (err) {
            const errorMessage =
                "Không thể làm mới cuộc trò chuyện. Vui lòng thử lại sau.";
            console.error("Chatbot reset error:", err);
            renderMessageDOM(errorMessage, "bot");
            window.ICMToast?.(errorMessage, "error");
        } finally {
            busy = false;
            input.disabled = false;
            sendButton.disabled = false;
            resetButton.disabled = false;

            if (!windowEl.hidden) {
                input.focus();
            }
            scrollToBottom();
        }
    });

    document.addEventListener("keydown", event => {
        if (event.key === "Escape" && !windowEl.hidden) {
            setOpen(false);
            toggle.focus();
        }
    });

    function scrollToBottom() {
        requestAnimationFrame(() => {
            requestAnimationFrame(() => {
                messages.scrollTop = messages.scrollHeight;
            });
        });
    }

    function renderMessageDOM(text, role = "bot", actions = []) {
        const item = document.createElement("div");
        item.className = `chatbot-message ${role}`;

        if (role === "bot") {
            const avatar = document.createElement("div");
            avatar.className = "chatbot-message-avatar";

            const icon = document.createElement("i");
            icon.className = "bi bi-robot";

            avatar.appendChild(icon);
            item.appendChild(avatar);
        }

        const bubble = document.createElement("div");
        bubble.className = "chatbot-bubble";

        const textDiv = document.createElement("div");
        textDiv.className = "chatbot-bubble-text";
        if (role === "bot") {
            appendFormattedText(textDiv, text);
        } else {
            textDiv.textContent = String(text ?? "");
        }
        bubble.appendChild(textDiv);

        if (role === "bot" && Array.isArray(actions) && actions.length > 0) {
            const actionsContainer = document.createElement("div");
            actionsContainer.className = "chatbot-actions";

            for (const act of actions) {
                if (!act || !act.label || !act.url) continue;
                if (!isSafeUrl(act.url)) continue;

                const link = document.createElement("a");
                link.className = "chatbot-action-link";
                link.href = act.url.trim();
                link.textContent = String(act.label);
                actionsContainer.appendChild(link);
            }

            if (actionsContainer.childNodes.length > 0) {
                bubble.appendChild(actionsContainer);
            }
        }

        item.appendChild(bubble);
        messages.appendChild(item);

        scrollToBottom();
        return item;
    }

    function addMessage(text, role = "bot", actions = []) {
        const safeActions = Array.isArray(actions) ? actions : [];
        const item = renderMessageDOM(text, role, safeActions);
        historyItems.push({
            text: String(text ?? ""),
            role,
            actions: safeActions
        });
        saveState();
        return item;
    }

    function renderSuggestions(suggestionList) {
        if (!suggestions || !Array.isArray(suggestionList) || suggestionList.length === 0) {
            return;
        }

        const fragment = document.createDocumentFragment();
        for (const q of suggestionList) {
            if (typeof q !== "string" || !q.trim()) continue;
            const trimmed = q.trim();

            const btn = document.createElement("button");
            btn.type = "button";
            btn.className = "chatbot-suggestion";
            btn.dataset.question = trimmed;

            const icon = document.createElement("i");
            icon.className = "bi bi-chat-right-text";
            icon.setAttribute("aria-hidden", "true");

            btn.appendChild(icon);
            btn.appendChild(document.createTextNode(trimmed));
            fragment.appendChild(btn);
        }

        if (fragment.childNodes.length > 0) {
            suggestions.replaceChildren(fragment);
        }
    }

    function showTyping() {
        const item = document.createElement("div");
        item.className = "chatbot-message bot";

        const avatar = document.createElement("div");
        avatar.className = "chatbot-message-avatar";

        const icon = document.createElement("i");
        icon.className = "bi bi-robot";
        avatar.appendChild(icon);

        const bubble = document.createElement("div");
        bubble.className = "chatbot-bubble";

        const typing = document.createElement("div");
        typing.className = "chatbot-typing";
        typing.setAttribute("aria-label", "Đang trả lời");

        for (let i = 0; i < 3; i++) {
            typing.appendChild(document.createElement("span"));
        }

        bubble.appendChild(typing);
        item.append(avatar, bubble);
        messages.appendChild(item);

        scrollToBottom();
        return item;
    }

    async function sendMessage(question) {
        question = question.trim();

        if (!question || busy) return;

        busy = true;
        input.value = "";
        input.disabled = true;
        sendButton.disabled = true;
        if (resetButton) resetButton.disabled = true;

        addMessage(question, "user");
        const typing = showTyping();

        try {
            const headers = {
                "Content-Type": "application/json"
            };
            const csrfToken = getCsrfToken();
            if (csrfToken) {
                headers["X-CSRFToken"] = csrfToken;
            }

            const response = await fetch("/api/chatbot", {
                method: "POST",
                headers,
                credentials: "same-origin",
                body: JSON.stringify({
                    message: question
                })
            });

            let data = null;
            try {
                data = await response.json();
            } catch (parseErr) {
                data = null;
            }

            if (!response.ok) {
                typing.remove();
                const errorMessage =
                    data && typeof data.error === "string" && data.error.trim()
                        ? data.error.trim()
                        : "Không thể xử lý câu hỏi. Vui lòng thử lại sau.";
                addMessage(errorMessage, "bot");
                scrollToBottom();
                return;
            }

            typing.remove();

            if (data && Array.isArray(data.suggestions) && data.suggestions.length > 0) {
                currentSuggestions = data.suggestions;
                renderSuggestions(data.suggestions);
            }

            addMessage(
                (data && data.reply) || "Mình chưa có câu trả lời phù hợp.",
                "bot",
                (data && data.actions) || []
            );
            scrollToBottom();
        } catch (error) {
            typing.remove();

            addMessage(
                "Xin lỗi, chatbot đang gặp sự cố. " +
                "Vui lòng thử lại sau."
            );
            scrollToBottom();
            console.error("Chatbot error:", error);
        } finally {
            busy = false;
            input.disabled = false;
            sendButton.disabled = false;
            if (resetButton) resetButton.disabled = false;

            if (!windowEl.hidden) {
                input.focus();
            }
        }
    }

    form.addEventListener("submit", event => {
        event.preventDefault();
        sendMessage(input.value);
    });

    suggestions?.addEventListener("click", event => {
        const button = event.target.closest("[data-question]");
        if (!button) return;

        sendMessage(button.dataset.question);
    });

    restoreState();
});
