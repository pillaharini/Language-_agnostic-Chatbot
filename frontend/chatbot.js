// Premium Chatbot JavaScript
const API_BASE_URL = 'http://localhost:8000/api';

let currentUserId = null;
let currentConversationId = null;
let conversationHistory = [];
let isSidebarOpen = false;

// DOM Elements
const messagesContainer = document.getElementById('messages-container');
const welcomeScreen = document.getElementById('welcome-screen');
const messagesArea = document.getElementById('messages-area');
const messageInput = document.getElementById('message-input');
const sendBtn = document.getElementById('send-btn');
const statusText = document.getElementById('status-text');
const historyList = document.getElementById('history-list');
const newChatBtn = document.getElementById('new-chat-btn');
const sidebar = document.getElementById('sidebar');
const sidebarToggle = document.getElementById('sidebar-toggle');
const menuBtn = document.getElementById('menu-btn');
const clearChatBtn = document.getElementById('clear-chat-btn');
const loadingOverlay = document.getElementById('loading-overlay');

// Auto-resize textarea
function autoResizeTextarea() {
    messageInput.style.height = 'auto';
    messageInput.style.height = Math.min(messageInput.scrollHeight, 120) + 'px';
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    // Enable/disable send button based on input
    messageInput.addEventListener('input', () => {
        autoResizeTextarea();
        const hasText = messageInput.value.trim().length > 0;
        sendBtn.disabled = !hasText;
    });

    messageInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });

    sendBtn.addEventListener('click', sendMessage);
    newChatBtn.addEventListener('click', startNewChat);
    clearChatBtn.addEventListener('click', clearCurrentChat);

    sidebarToggle.addEventListener('click', toggleSidebar);
    menuBtn.addEventListener('click', toggleSidebar);

    // Quick chips
    document.querySelectorAll('.chip').forEach(chip => {
        chip.addEventListener('click', () => {
            const query = chip.getAttribute('data-query');
            messageInput.value = query;
            autoResizeTextarea();
            sendBtn.disabled = false;
            sendMessage();
        });
    });

    // Health check
    checkHealth();
    setInterval(checkHealth, 30000);
});

function toggleSidebar() {
    isSidebarOpen = !isSidebarOpen;
    if (isSidebarOpen) {
        sidebar.classList.add('open');
    } else {
        sidebar.classList.remove('open');
    }
}

function startNewChat() {
    // Save current conversation to history
    if (conversationHistory.length > 0) {
        addHistoryItem(conversationHistory[0]?.text || 'New chat');
    }
    // Reset current conversation
    currentConversationId = null;
    conversationHistory = [];
    messagesContainer.innerHTML = '';
    messagesContainer.style.display = 'none';
    welcomeScreen.style.display = 'flex';
}

function clearCurrentChat() {
    messagesContainer.innerHTML = '';
    conversationHistory = [];
    messagesContainer.style.display = 'none';
    welcomeScreen.style.display = 'flex';
}

function addHistoryItem(title) {
    const item = document.createElement('div');
    item.className = 'history-item';
    item.innerHTML = `
        <i class="fas fa-comment-dots"></i>
        <span>${title}</span>
    `;
    historyList.prepend(item);
}

// Send message
async function sendMessage() {
    const text = messageInput.value.trim();
    if (!text) return;

    // Show messages view
    welcomeScreen.style.display = 'none';
    messagesContainer.style.display = 'flex';

    // Append user message locally
    appendMessage('user', text);
    conversationHistory.push({ role: 'user', text });

    // Clear input
    messageInput.value = '';
    autoResizeTextarea();
    sendBtn.disabled = true;

    // Show typing
    const typingId = showTypingIndicator();

    try {
        const response = await fetch(`${API_BASE_URL}/chat/message`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                message: text,
                channel: 'web',
                user_id: currentUserId,
            }),
        });

        if (!response.ok) {
            throw new Error('Failed to get response from server');
        }

        const data = await response.json();

        if (data.conversation_id) {
            currentConversationId = data.conversation_id;
        }

        removeTypingIndicator(typingId);

        const botText = data.response || 'I could not find an answer. Please contact the office.';
        appendMessage('bot', botText, {
            intent: data.intent,
            confidence: data.confidence,
            detected_language: data.detected_language,
            requires_human: data.requires_human,
        });
        conversationHistory.push({ role: 'bot', text: botText });

        // Human fallback visual hint
        if (data.requires_human) {
            statusText.innerHTML = '<span class="status-dot"></span> Human help suggested';
        }
    } catch (error) {
        console.error(error);
        removeTypingIndicator(typingId);
        appendMessage('bot', 'Sorry, I had an issue answering that. Please try again or contact the office.', {
            isError: true,
        });
    }
}

function appendMessage(sender, text, meta = {}) {
    const row = document.createElement('div');
    row.className = `message-row ${sender}`;

    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.innerHTML = sender === 'user'
        ? '<i class="fas fa-user"></i>'
        : '<i class="fas fa-robot"></i>';

    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';
    if (meta.isError) {
        bubble.classList.add('error-bubble');
    }
    bubble.textContent = text;

    const metaDiv = document.createElement('div');
    metaDiv.className = 'message-meta';
    const time = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

    if (sender === 'bot' && meta.intent) {
        const confidence = meta.confidence != null ? Math.round(meta.confidence * 100) : null;
        metaDiv.textContent = confidence != null
            ? `${time} · Intent: ${meta.intent} (${confidence}%)`
            : `${time}`;
    } else {
        metaDiv.textContent = time;
    }

    bubble.appendChild(metaDiv);

    if (sender === 'bot' && meta.requires_human) {
        const helpDiv = document.createElement('div');
        helpDiv.className = 'message-meta';
        helpDiv.textContent = 'This looks complex. You can also contact the office: office@college.edu';
        bubble.appendChild(helpDiv);
    }

    if (sender === 'user') {
        row.appendChild(bubble);
        row.appendChild(avatar);
    } else {
        row.appendChild(avatar);
        row.appendChild(bubble);
    }

    messagesContainer.appendChild(row);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function showTypingIndicator() {
    const row = document.createElement('div');
    row.className = 'message-row bot';
    row.id = 'typing-indicator';

    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.innerHTML = '<i class="fas fa-robot"></i>';

    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';

    const typing = document.createElement('div');
    typing.className = 'typing-bubble';
    for (let i = 0; i < 3; i++) {
        const dot = document.createElement('div');
        dot.className = 'typing-dot';
        typing.appendChild(dot);
    }

    bubble.appendChild(typing);
    row.appendChild(avatar);
    row.appendChild(bubble);

    messagesContainer.appendChild(row);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;

    return 'typing-indicator';
}

function removeTypingIndicator(id) {
    const el = document.getElementById(id);
    if (el) el.remove();
}

// Health check
async function checkHealth() {
    try {
        const res = await fetch(`${API_BASE_URL}/health`);
        const data = await res.json();
        if (data.status === 'healthy') {
            statusText.innerHTML = '<span class="status-dot"></span> Online';
        } else {
            statusText.textContent = 'Issues detected';
        }
    } catch {
        statusText.textContent = 'Offline';
    }
}

