document.addEventListener("DOMContentLoaded", () => {
    const chatMessages = document.getElementById("chat-messages");
    const chatForm = document.getElementById("chat-form");
    const userInput = document.getElementById("user-input");
    const sendBtn = document.getElementById("send-btn");
    const clearChatBtn = document.getElementById("clear-chat-btn");
    const suggestionButtons = document.querySelectorAll(".suggestion-btn");

    const welcomeText =
        window.CYBER_SHIELD_WELCOME ||
        "Hello! Welcome to Cyber Shield. How can I help you stay safe online?";

    function scrollToBottom() {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    function createMessageElement(sender, text, options = {}) {
        const { category = "", isError = false } = options;

        const wrapper = document.createElement("div");
        wrapper.className = `message ${sender}-message`;

        const avatar = document.createElement("div");
        avatar.className = `avatar ${sender}-avatar`;
        avatar.setAttribute("aria-hidden", "true");
        avatar.textContent = sender === "user" ? "You" : "CS";

        const content = document.createElement("div");
        content.className = "message-content";

        const meta = document.createElement("div");
        meta.className = "message-meta";
        meta.textContent = sender === "user" ? "You" : "Cyber Shield";

        const bubble = document.createElement("div");
        bubble.className = "message-bubble";
        if (isError) {
            bubble.classList.add("error-bubble");
        }

        if (sender === "bot" && category && !["Greeting", "Courtesy", "Goodbye", "Prompt", "Fallback"].includes(category)) {
            const tag = document.createElement("div");
            tag.className = "category-tag";
            tag.textContent = category;
            bubble.appendChild(tag);

            const textNode = document.createElement("div");
            textNode.textContent = text;
            bubble.appendChild(textNode);
        } else {
            bubble.textContent = text;
        }

        content.appendChild(meta);
        content.appendChild(bubble);

        wrapper.appendChild(avatar);
        wrapper.appendChild(content);

        return wrapper;
    }

    function appendMessage(sender, text, options = {}) {
        const messageEl = createMessageElement(sender, text, options);
        chatMessages.appendChild(messageEl);
        scrollToBottom();
    }

    function showTypingIndicator() {
        const indicator = createMessageElement("bot", "Typing...");
        indicator.id = "typing-indicator";
        chatMessages.appendChild(indicator);
        scrollToBottom();
    }

    function removeTypingIndicator() {
        const indicator = document.getElementById("typing-indicator");
        if (indicator) {
            indicator.remove();
        }
    }

    async function sendMessage(rawText) {
        const message = rawText.trim();
        if (!message) {
            return;
        }

        appendMessage("user", message);
        userInput.value = "";
        userInput.disabled = true;
        sendBtn.disabled = true;
        showTypingIndicator();

        try {
            const response = await fetch("/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({ message }),
            });

            const data = await response.json();
            removeTypingIndicator();

            if (!response.ok) {
                appendMessage(
                    "bot",
                    data.error || "Something went wrong. Please try again.",
                    { isError: true }
                );
                return;
            }

            appendMessage("bot", data.reply, { category: data.category });
        } catch (_err) {
            removeTypingIndicator();
            appendMessage(
                "bot",
                "Unable to reach the Cyber Shield server. Please make sure the Flask app is running.",
                { isError: true }
            );
        } finally {
            userInput.disabled = false;
            sendBtn.disabled = false;
            userInput.focus();
        }
    }

    chatForm.addEventListener("submit", (event) => {
        event.preventDefault();
        sendMessage(userInput.value);
    });

    suggestionButtons.forEach((button) => {
        button.addEventListener("click", () => {
            const question = button.getAttribute("data-question");
            if (question) {
                sendMessage(question);
            }
        });
    });

    clearChatBtn.addEventListener("click", () => {
        chatMessages.innerHTML = "";
        appendMessage("bot", welcomeText);
        userInput.focus();
    });
});
