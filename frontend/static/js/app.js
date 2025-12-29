console.log("✅ app.js loaded");
document.addEventListener("DOMContentLoaded", () => {

const chatBox = document.getElementById("chat-box");
const welcomeScreen = document.getElementById("welcome-screen");
const input = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const newChatBtn = document.getElementById("new-chat-btn");
const suggestionBtns = document.querySelectorAll(".suggestion-btn");
const charCount = document.getElementById("char-count");
const mobileMenuBtn = document.getElementById("mobile-menu-btn");
const sidebar = document.getElementById("sidebar");
const fileInput = document.getElementById("file-input");
const uploadBtn = document.getElementById("upload-btn");

// Mobile Recent Dropdown Elements
const mobileRecentBtn = document.getElementById("mobile-recent-btn");
const mobileRecentDropdown = document.getElementById("mobile-recent-dropdown");
const mobileRecentBackdrop = document.getElementById("mobile-recent-backdrop");
const mobileRecentClose = document.getElementById("mobile-recent-close");

// Current conversation tracking
let currentConversationId = window.currentConversationId || null;

function hideWelcome() {
    if (welcomeScreen) welcomeScreen.style.display = "none";
}

function formatMessage(text) {
    return text
        .replace(/```(\w*)\n?([\s\S]*?)```/g, '<pre><code>$2</code></pre>')
        .replace(/`([^`]+)`/g, '<code>$1</code>')
        .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
        .replace(/\n/g, '<br>');
}

function addMessage(text, role) {
    hideWelcome();

    const messageDiv = document.createElement("div");
    messageDiv.className = `message ${role}`;

    const avatar = role === "user" ? "👤" : "✦";

    messageDiv.innerHTML = `
        <div class="message-avatar">${avatar}</div>
        <div class="message-content">${formatMessage(text)}</div>
    `;

    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function showTyping() {
    hideWelcome();

    const typingDiv = document.createElement("div");
    typingDiv.className = "message assistant";
    typingDiv.id = "typing";
    typingDiv.innerHTML = `
        <div class="message-avatar">✦</div>
        <div class="message-content">
            <div class="typing-indicator">
                <span></span><span></span><span></span>
            </div>
        </div>
    `;
    chatBox.appendChild(typingDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function removeTyping() {
    const typing = document.getElementById("typing");
    if (typing) typing.remove();
}

async function sendMessage(messageText = null) {
    const message = messageText || input.value.trim();
    if (!message && (!fileInput || fileInput.files.length === 0)) return;

    input.disabled = true;
    sendBtn.disabled = true;
    input.value = "";
    updateCharCount();

    addMessage(message, "user");
    showTyping();

    try {
        const res = await fetch("/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                message,
                conversation_id: currentConversationId
            }),
            redirect: "follow"
        });

        // 🔴 Session expired → login page
        if (res.redirected) {
            window.location.href = res.url;
            return;
        }

        if (!res.ok) {
            removeTyping();
            addMessage("⚠️ Server error. Try again.", "assistant");
            return;
        }

        const contentType = res.headers.get("content-type") || "";
        if (!contentType.includes("application/json")) {
            removeTyping();
            addMessage("⚠️ Unexpected server response.", "assistant");
            return;
        }

        const data = await res.json();
        removeTyping();

        if (data.error) {
            addMessage(data.error, "assistant");
        } else {
            addMessage(data.reply, "assistant");

            if (data.conversation_id) {
                currentConversationId = data.conversation_id;
                refreshConversationList();
            }
        }

    } catch (err) {
        console.error(err);
        removeTyping();
        addMessage("❌ Connection error. Please try again.", "assistant");
    } finally {
        input.disabled = false;
        sendBtn.disabled = false;
        updateSendButtonState();
        input.focus();
    }
}

async function clearChat() {
    await fetch("/clear", { method: "POST" });
    currentConversationId = null;
    location.reload();
}

// 🗑️ DELETE CONVERSATION FUNCTION (NO CONFIRMATION)
async function deleteConversation(conversationId, event) {
    event.stopPropagation(); // Prevent triggering the load conversation click

    try {
        const res = await fetch(`/conversation/${conversationId}`, {
            method: "DELETE",
            headers: { "Content-Type": "application/json" }
        });

        if (!res.ok) {
            console.error("Failed to delete conversation");
            return;
        }

        // If we deleted the current conversation, clear the chat
        if (conversationId === currentConversationId) {
            currentConversationId = null;
            chatBox.innerHTML = "";
            if (welcomeScreen) {
                welcomeScreen.style.display = "flex";
            }
        }

        // Refresh the conversation list
        await refreshConversationList();
        
    } catch (err) {
        console.error("Delete error:", err);
    }
}

async function refreshConversationList() {
    try {
        const res = await fetch("/conversations");
        if (!res.ok) return;

        const conversations = await res.json();
        const list = document.getElementById("conversation-list");
        const mobileList = document.getElementById("mobile-recent-list");

        // Desktop conversation list with delete buttons
        const conversationHTML = conversations.map(conv => `
            <div class="conversation-item ${conv.id === currentConversationId ? 'active' : ''}" data-id="${conv.id}">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
                </svg>
                <span class="conv-title">${conv.title}</span>
                <button class="delete-conv" data-id="${conv.id}" title="Delete">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M3 6h18M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/>
                    </svg>
                </button>
            </div>
        `).join("");

        // Mobile conversation list with delete buttons
        const mobileConversationHTML = conversations.map(conv => `
            <div class="mobile-recent-item ${conv.id === currentConversationId ? 'active' : ''}" data-id="${conv.id}">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
                </svg>
                <div class="mobile-recent-content">
                    <div class="mobile-recent-title">${conv.title}</div>
                    <div class="mobile-recent-preview">Chat conversation</div>
                </div>
                <button class="mobile-delete-conv" data-id="${conv.id}" title="Delete">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M3 6h18M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/>
                    </svg>
                </button>
            </div>
        `).join("");

        list.innerHTML = conversationHTML;
        if (mobileList) mobileList.innerHTML = mobileConversationHTML;

        bindConversationHandlers();
        bindMobileRecentHandlers();
    } catch (err) {
        console.error(err);
    }
}

function bindConversationHandlers() {
    // Bind click to load conversation
    document.querySelectorAll(".conversation-item").forEach(item => {
        item.addEventListener("click", (e) => {
            // Don't load if clicking delete button
            if (e.target.closest(".delete-conv")) return;
            loadConversation(parseInt(item.dataset.id));
        });
    });

    // Bind delete buttons
    document.querySelectorAll(".delete-conv").forEach(btn => {
        btn.addEventListener("click", (e) => {
            const conversationId = parseInt(btn.dataset.id);
            deleteConversation(conversationId, e);
        });
    });
}

function bindMobileRecentHandlers() {
    // Bind click to load conversation
    document.querySelectorAll(".mobile-recent-item").forEach(item => {
        item.addEventListener("click", (e) => {
            // Don't load if clicking delete button
            if (e.target.closest(".mobile-delete-conv")) return;
            loadConversation(parseInt(item.dataset.id));
            closeMobileRecent();
        });
    });

    // Bind delete buttons in mobile view
    document.querySelectorAll(".mobile-delete-conv").forEach(btn => {
        btn.addEventListener("click", (e) => {
            const conversationId = parseInt(btn.dataset.id);
            deleteConversation(conversationId, e);
        });
    });
}

async function loadConversation(id) {
    const res = await fetch(`/conversation/${id}`);
    if (!res.ok) return;

    const data = await res.json();
    chatBox.innerHTML = "";
    currentConversationId = id;

    data.messages.forEach(msg => {
        addMessage(msg.content, msg.role);
    });
}

function updateSendButtonState() {
    const hasText = input.value.trim().length > 0;
    const hasFile = fileInput && fileInput.files.length > 0;

    if (hasText || hasFile) {
        sendBtn.disabled = false;
        sendBtn.classList.add("enabled");
    } else {
        sendBtn.disabled = true;
        sendBtn.classList.remove("enabled");
    }
}

function updateCharCount() {
    if (!charCount) return;
    const count = input.value.length;
    charCount.textContent = `${count}/4000`;
    charCount.style.color = count > 3800 ? "#ef4444" : "";
}

function toggleSidebar() {
    sidebar.classList.toggle("active");
}

// Mobile Recent Dropdown Functions
function openMobileRecent() {
    if (mobileRecentDropdown) {
        mobileRecentDropdown.classList.add("active");
        document.body.style.overflow = "hidden";
    }
}

function closeMobileRecent() {
    if (mobileRecentDropdown) {
        mobileRecentDropdown.classList.remove("active");
        document.body.style.overflow = "";
    }
}

async function analyzeFile(file, query = "Analyze this file") {
    const formData = new FormData();
    formData.append("file", file);
    formData.append("query", query);

    addMessage(`📎 Uploaded: ${file.name}`, "user");
    showTyping();

    try {
        const res = await fetch("/analyze", {
            method: "POST",
            body: formData,
            credentials: "same-origin"
        });

        if (!res.ok) {
            removeTyping();
            addMessage("❌ File analysis failed.", "assistant");
            return;
        }

        const data = await res.json();
        removeTyping();
        addMessage(data.reply, "assistant");

    } catch (err) {
        removeTyping();
        addMessage("❌ Error analyzing file.", "assistant");
        console.error(err);
    }
}

// EVENTS
sendBtn.addEventListener("click", () => sendMessage());

input.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

input.addEventListener("input", () => {
    updateCharCount();
    updateSendButtonState();
});

newChatBtn.addEventListener("click", clearChat);

suggestionBtns.forEach(btn => {
    btn.addEventListener("click", () => sendMessage(btn.dataset.msg));
});

if (uploadBtn && fileInput) {
    uploadBtn.addEventListener("click", () => {
        fileInput.click();
    });

    fileInput.addEventListener("change", () => {
        const file = fileInput.files[0];
        if (!file) return;
        updateSendButtonState();

        analyzeFile(file);
        fileInput.value = "";
    });
}

if (mobileMenuBtn) {
    mobileMenuBtn.addEventListener("click", toggleSidebar);
}

if (mobileRecentBtn) {
    mobileRecentBtn.addEventListener("click", openMobileRecent);
}

if (mobileRecentClose) {
    mobileRecentClose.addEventListener("click", closeMobileRecent);
}

if (mobileRecentBackdrop) {
    mobileRecentBackdrop.addEventListener("click", closeMobileRecent);
}

document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && mobileRecentDropdown.classList.contains("active")) {
        closeMobileRecent();
    }
});

bindConversationHandlers();
bindMobileRecentHandlers();
updateSendButtonState();
input.focus();

});