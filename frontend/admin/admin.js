// Admin Dashboard JavaScript
const API_BASE_URL = 'http://localhost:8000/api';

let currentSection = 'dashboard';
let editingKbId = null;

// Get auth token
function getAuthToken() {
    return localStorage.getItem('admin_token') || sessionStorage.getItem('admin_token');
}

// Get auth headers
function getAuthHeaders() {
    const token = getAuthToken();
    return {
        'Content-Type': 'application/json',
        ...(token && { 'Authorization': `Bearer ${token}` }),
    };
}

// Check authentication
function checkAuth() {
    const isLoggedIn = localStorage.getItem('admin_logged_in') === 'true' || 
                       sessionStorage.getItem('admin_logged_in') === 'true';
    const token = getAuthToken();
    
    if (!isLoggedIn || !token) {
        window.location.href = '../login.html';
        return false;
    }
    return true;
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    // Check authentication first
    if (!checkAuth()) {
        return;
    }
    
    setupEventListeners();
    loadDashboard();
    loadKnowledgeBase();
    loadUnansweredQueries();
    loadTrainingLogs();
    loadAnalytics();
});

// Event Listeners
function setupEventListeners() {
    // Navigation
    document.querySelectorAll('.nav-item').forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            const section = item.getAttribute('data-section');
            if (section) {
                switchSection(section);
            }
        });
    });

    // KB Modal - Add buttons
    const addKbBtn = document.getElementById('add-kb-btn');
    const addKbModalBtn = document.getElementById('add-kb-modal-btn');
    
    if (addKbBtn) {
        addKbBtn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            openKbModal();
        });
    }
    
    if (addKbModalBtn) {
        addKbModalBtn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            openKbModal();
        });
    }
    
    // KB Modal - Close buttons
    const closeKbModalBtn = document.getElementById('close-kb-modal');
    const cancelKbBtn = document.getElementById('cancel-kb-btn');
    const kbForm = document.getElementById('kb-form');
    
    if (closeKbModalBtn) {
        closeKbModalBtn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            closeKbModal();
        });
    }
    
    if (cancelKbBtn) {
        cancelKbBtn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            closeKbModal();
        });
    }
    
    if (kbForm) {
        kbForm.addEventListener('submit', (e) => {
            e.preventDefault();
            e.stopPropagation();
            saveKbEntry(e);
        });
    }

    // Train Modal
    const closeTrainModalBtn = document.getElementById('close-train-modal');
    const cancelTrainBtn = document.getElementById('cancel-train-btn');
    const trainForm = document.getElementById('train-form');
    
    if (closeTrainModalBtn) {
        closeTrainModalBtn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            closeTrainModal();
        });
    }
    
    if (cancelTrainBtn) {
        cancelTrainBtn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            closeTrainModal();
        });
    }
    
    if (trainForm) {
        trainForm.addEventListener('submit', (e) => {
            e.preventDefault();
            e.stopPropagation();
            trainQuery(e);
        });
    }

    // Refresh
    const refreshBtn = document.getElementById('refresh-unanswered-btn');
    if (refreshBtn) {
        refreshBtn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            loadUnansweredQueries();
        });
    }
    
    // Refresh Analytics
    const refreshAnalyticsBtn = document.getElementById('refresh-analytics-btn');
    if (refreshAnalyticsBtn) {
        refreshAnalyticsBtn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            loadAnalytics();
        });
    }
    
    // Close modal on background click
    document.querySelectorAll('.modal').forEach(modal => {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                modal.classList.remove('active');
            }
        });
    });
}

// Section Switching
function switchSection(section) {
    currentSection = section;

    // Update nav
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
        if (item.getAttribute('data-section') === section) {
            item.classList.add('active');
        }
    });

    // Update content
    document.querySelectorAll('.content-section').forEach(sec => {
        sec.classList.remove('active');
    });
    document.getElementById(`${section}-section`)?.classList.add('active');

    // Update title
    const titles = {
        dashboard: 'Dashboard',
        'knowledge-base': 'Knowledge Base',
        unanswered: 'Unanswered Queries',
        training: 'Training Logs',
        analytics: 'Analytics',
    };
    document.getElementById('page-title').textContent = titles[section] || 'Dashboard';
    
    // Load analytics when switching to analytics section
    if (section === 'analytics') {
        loadAnalytics();
    }
}

// Load Dashboard
async function loadDashboard() {
    try {
        const response = await fetch(`${API_BASE_URL}/admin/analytics`, {
            headers: getAuthHeaders(),
        });
        const data = await response.json();

        document.getElementById('stat-conversations').textContent = data.total_conversations || 0;
        document.getElementById('stat-messages').textContent = data.total_messages || 0;
        document.getElementById('stat-unanswered').textContent = data.pending_unanswered_queries || 0;
        document.getElementById('stat-kb').textContent = data.total_knowledge_base_entries || 0;

        // Update badge
        const badge = document.getElementById('unanswered-badge');
        if (badge) {
            const count = data.pending_unanswered_queries || 0;
            badge.textContent = count;
            badge.style.display = count > 0 ? 'block' : 'none';
        }
    } catch (error) {
        console.error('Error loading dashboard:', error);
    }
}

// Load Knowledge Base
async function loadKnowledgeBase() {
    try {
        const response = await fetch(`${API_BASE_URL}/admin/knowledge-base`, {
            headers: getAuthHeaders(),
        });
        const data = await response.json();

        const tbody = document.getElementById('kb-table-body');
        if (!tbody) return;

        if (data.entries.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" class="loading">No entries found</td></tr>';
            return;
        }

        tbody.innerHTML = data.entries.map(entry => `
            <tr>
                <td>${entry.id}</td>
                <td><strong>${entry.intent}</strong></td>
                <td>
                    <div style="max-width: 300px; overflow: hidden; text-overflow: ellipsis;">
                        ${entry.question_variants.slice(0, 2).join(', ')}
                        ${entry.question_variants.length > 2 ? ` +${entry.question_variants.length - 2} more` : ''}
                    </div>
                </td>
                <td>
                    <div style="max-width: 300px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">
                        ${entry.answer.substring(0, 100)}${entry.answer.length > 100 ? '...' : ''}
                    </div>
                </td>
                <td>${entry.base_language}</td>
                <td>
                    <div class="query-actions">
                        <button class="btn btn-sm btn-secondary" onclick="editKbEntry(${entry.id})">
                            <i class="fas fa-edit"></i>
                        </button>
                        <button class="btn btn-sm btn-danger" onclick="deleteKbEntry(${entry.id})">
                            <i class="fas fa-trash"></i>
                        </button>
                    </div>
                </td>
            </tr>
        `).join('');
    } catch (error) {
        console.error('Error loading knowledge base:', error);
        document.getElementById('kb-table-body').innerHTML = 
            '<tr><td colspan="6" class="loading">Error loading data</td></tr>';
    }
}

// Open KB Modal
function openKbModal(entry = null) {
    const modal = document.getElementById('kb-modal');
    const form = document.getElementById('kb-form');
    
    if (!modal) {
        console.error('KB modal not found');
        return;
    }
    
    if (entry) {
        editingKbId = entry.id;
        const titleEl = document.getElementById('modal-title');
        if (titleEl) titleEl.textContent = 'Edit Knowledge Base Entry';
        const idEl = document.getElementById('kb-id');
        if (idEl) idEl.value = entry.id;
        const intentEl = document.getElementById('kb-intent');
        if (intentEl) intentEl.value = entry.intent;
        const variantsEl = document.getElementById('kb-question-variants');
        if (variantsEl) variantsEl.value = entry.question_variants.join('\n');
        const answerEl = document.getElementById('kb-answer');
        if (answerEl) answerEl.value = entry.answer;
        const langEl = document.getElementById('kb-language');
        if (langEl) langEl.value = entry.base_language;
    } else {
        editingKbId = null;
        const titleEl = document.getElementById('modal-title');
        if (titleEl) titleEl.textContent = 'Add Knowledge Base Entry';
        if (form) form.reset();
        const idEl = document.getElementById('kb-id');
        if (idEl) idEl.value = '';
    }
    
    modal.classList.add('active');
    console.log('KB modal opened');
}

// Close KB Modal
function closeKbModal() {
    document.getElementById('kb-modal').classList.remove('active');
    document.getElementById('kb-form').reset();
    editingKbId = null;
}

// Save KB Entry
async function saveKbEntry(e) {
    e.preventDefault();

    const intent = document.getElementById('kb-intent').value;
    const variants = document.getElementById('kb-question-variants').value.split('\n').filter(v => v.trim());
    const answer = document.getElementById('kb-answer').value;
    const language = document.getElementById('kb-language').value;

    try {
        const url = editingKbId 
            ? `${API_BASE_URL}/admin/knowledge-base/${editingKbId}`
            : `${API_BASE_URL}/admin/knowledge-base`;
        
        const method = editingKbId ? 'PUT' : 'POST';
        const body = editingKbId 
            ? { intent, question_variants: variants, answer }
            : { intent, question_variants: variants, answer, base_language: language };

        const response = await fetch(url, {
            method,
            headers: getAuthHeaders(),
            body: JSON.stringify(body),
        });

        if (!response.ok) throw new Error('Failed to save');

        closeKbModal();
        loadKnowledgeBase();
        alert('Knowledge base entry saved successfully!');
    } catch (error) {
        console.error('Error saving KB entry:', error);
        alert('Error saving entry. Please try again.');
    }
}

// Edit KB Entry
async function editKbEntry(id) {
    try {
        const response = await fetch(`${API_BASE_URL}/admin/knowledge-base`, {
            headers: getAuthHeaders(),
        });
        const data = await response.json();
        const entry = data.entries.find(e => e.id === id);
        if (entry) {
            openKbModal(entry);
        }
    } catch (error) {
        console.error('Error loading entry:', error);
    }
}

// Delete KB Entry
async function deleteKbEntry(id) {
    if (!confirm('Are you sure you want to delete this entry?')) return;

    try {
        const response = await fetch(`${API_BASE_URL}/admin/knowledge-base/${id}`, {
            method: 'DELETE',
            headers: getAuthHeaders(),
        });

        if (!response.ok) throw new Error('Failed to delete');

        loadKnowledgeBase();
        alert('Entry deleted successfully!');
    } catch (error) {
        console.error('Error deleting entry:', error);
        alert('Error deleting entry. Please try again.');
    }
}

// Load Unanswered Queries
async function loadUnansweredQueries() {
    try {
        const response = await fetch(`${API_BASE_URL}/admin/unanswered-queries?status=pending`, {
            headers: getAuthHeaders(),
        });
        const data = await response.json();

        const container = document.getElementById('unanswered-queries-list');
        if (!container) return;

        if (data.queries.length === 0) {
            container.innerHTML = '<div class="loading">No pending queries</div>';
            return;
        }

        container.innerHTML = data.queries.map(query => `
            <div class="query-card">
                <div class="query-header">
                    <div class="query-text">${query.question}</div>
                </div>
                <div class="query-meta">
                    <span><i class="fas fa-language"></i> ${query.detected_language || 'Unknown'}</span>
                    <span><i class="fas fa-chart-line"></i> Asked ${query.frequency} time(s)</span>
                    <span><i class="fas fa-clock"></i> ${new Date(query.last_seen_at).toLocaleString()}</span>
                </div>
                <div class="query-actions" style="margin-top: 12px;">
                    <button class="btn btn-primary btn-sm" onclick="openTrainModal(${query.id}, '${query.question.replace(/'/g, "\\'")}')">
                        <i class="fas fa-brain"></i> Train
                    </button>
                </div>
            </div>
        `).join('');

        // Update badge
        const badge = document.getElementById('unanswered-badge');
        if (badge) {
            badge.textContent = data.queries.length;
            badge.style.display = data.queries.length > 0 ? 'block' : 'none';
        }
    } catch (error) {
        console.error('Error loading unanswered queries:', error);
        document.getElementById('unanswered-queries-list').innerHTML = 
            '<div class="loading">Error loading data</div>';
    }
}

// Open Train Modal
function openTrainModal(queryId, question) {
    document.getElementById('train-query-id').value = queryId;
    document.getElementById('train-original-query').textContent = question;
    document.getElementById('train-modal').classList.add('active');
}

// Close Train Modal
function closeTrainModal() {
    document.getElementById('train-modal').classList.remove('active');
    document.getElementById('train-form').reset();
}

// Train Query
async function trainQuery(e) {
    e.preventDefault();

    const queryId = document.getElementById('train-query-id').value;
    const intent = document.getElementById('train-intent').value;
    const answer = document.getElementById('train-answer').value;
    const variantsText = document.getElementById('train-variants').value;
    const variants = variantsText ? variantsText.split('\n').filter(v => v.trim()) : null;

    try {
        const response = await fetch(`${API_BASE_URL}/admin/train-query`, {
            method: 'POST',
            headers: getAuthHeaders(),
            body: JSON.stringify({
                unanswered_id: parseInt(queryId),
                intent,
                answer,
                question_variants: variants,
            }),
        });

        if (!response.ok) throw new Error('Failed to train');

        const data = await response.json();
        closeTrainModal();
        loadUnansweredQueries();
        loadKnowledgeBase();
        loadDashboard();
        alert(`Model trained successfully! New version: ${data.model_version}`);
    } catch (error) {
        console.error('Error training query:', error);
        alert('Error training query. Please try again.');
    }
}

// Load Training Logs
async function loadTrainingLogs() {
    try {
        const response = await fetch(`${API_BASE_URL}/admin/training-logs`, {
            headers: getAuthHeaders(),
        });
        const data = await response.json();

        const tbody = document.getElementById('training-table-body');
        if (!tbody) return;

        if (data.logs.length === 0) {
            tbody.innerHTML = '<tr><td colspan="4" class="loading">No training logs</td></tr>';
            return;
        }

        tbody.innerHTML = data.logs.map(log => `
            <tr>
                <td><strong>${log.model_version}</strong></td>
                <td>${new Date(log.trained_on).toLocaleString()}</td>
                <td>${log.data_size} samples</td>
                <td>${log.notes || '-'}</td>
            </tr>
        `).join('');
    } catch (error) {
        console.error('Error loading training logs:', error);
        document.getElementById('training-table-body').innerHTML = 
            '<tr><td colspan="4" class="loading">Error loading data</td></tr>';
    }
}

// Load Analytics
async function loadAnalytics() {
    try {
        const response = await fetch(`${API_BASE_URL}/admin/analytics`, {
            headers: getAuthHeaders(),
        });
        const data = await response.json();

        // Update overview stats
        document.getElementById('analytics-conversations').textContent = data.total_conversations || 0;
        document.getElementById('analytics-messages').textContent = data.total_messages || 0;
        document.getElementById('analytics-users').textContent = data.total_users || 0;
        document.getElementById('analytics-accuracy').textContent = `${data.response_accuracy || 0}%`;

        // Language Distribution
        const langContainer = document.getElementById('language-distribution');
        if (langContainer) {
            const langData = data.language_distribution || {};
            if (Object.keys(langData).length === 0) {
                langContainer.innerHTML = '<div class="loading">No language data available</div>';
            } else {
                const langNames = {
                    'en': 'English',
                    'hi': 'Hindi',
                    'te': 'Telugu',
                    'ta': 'Tamil',
                    'kn': 'Kannada',
                };
                const total = Object.values(langData).reduce((a, b) => a + b, 0);
                langContainer.innerHTML = Object.entries(langData)
                    .sort((a, b) => b[1] - a[1])
                    .map(([lang, count]) => {
                        const percentage = total > 0 ? ((count / total) * 100).toFixed(1) : 0;
                        return `
                            <div class="analytics-item">
                                <div class="analytics-item-label">
                                    <span>${langNames[lang] || lang.toUpperCase()}</span>
                                    <span class="analytics-item-value">${count} (${percentage}%)</span>
                                </div>
                                <div class="analytics-bar">
                                    <div class="analytics-bar-fill" style="width: ${percentage}%"></div>
                                </div>
                            </div>
                        `;
                    }).join('');
            }
        }

        // Intent Distribution
        const intentContainer = document.getElementById('intent-distribution');
        if (intentContainer) {
            const intentData = data.intent_distribution || {};
            if (Object.keys(intentData).length === 0) {
                intentContainer.innerHTML = '<div class="loading">No intent data available</div>';
            } else {
                intentContainer.innerHTML = Object.entries(intentData)
                    .map(([intent, count]) => {
                        const intentName = intent.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase());
                        return `
                            <div class="analytics-item">
                                <div class="analytics-item-label">
                                    <span><strong>${intentName}</strong></span>
                                    <span class="analytics-item-value">${count} queries</span>
                                </div>
                            </div>
                        `;
                    }).join('');
            }
        }

        // Top Unanswered Queries
        const unansweredContainer = document.getElementById('top-unanswered');
        if (unansweredContainer) {
            const unansweredData = data.top_unanswered_queries || [];
            if (unansweredData.length === 0) {
                unansweredContainer.innerHTML = '<div class="loading">No unanswered queries</div>';
            } else {
                unansweredContainer.innerHTML = unansweredData.map((q, idx) => `
                    <div class="analytics-item">
                        <div class="analytics-item-label">
                            <span><strong>#${idx + 1}</strong> ${q.question}</span>
                            <span class="analytics-item-value">${q.frequency}x asked</span>
                        </div>
                        <div class="analytics-meta">
                            <span><i class="fas fa-language"></i> ${q.language || 'Unknown'}</span>
                        </div>
                    </div>
                `).join('');
            }
        }

        // Daily Stats
        const dailyContainer = document.getElementById('daily-stats');
        if (dailyContainer) {
            const dailyData = data.daily_stats || [];
            if (dailyData.length === 0) {
                dailyContainer.innerHTML = '<div class="loading">No daily data available</div>';
            } else {
                const maxCount = Math.max(...dailyData.map(d => d.count), 1);
                dailyContainer.innerHTML = dailyData.map(day => {
                    const date = new Date(day.date);
                    const dateStr = date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
                    const percentage = (day.count / maxCount) * 100;
                    return `
                        <div class="analytics-item">
                            <div class="analytics-item-label">
                                <span>${dateStr}</span>
                                <span class="analytics-item-value">${day.count} messages</span>
                            </div>
                            <div class="analytics-bar">
                                <div class="analytics-bar-fill" style="width: ${percentage}%"></div>
                            </div>
                        </div>
                    `;
                }).join('');
            }
        }
    } catch (error) {
        console.error('Error loading analytics:', error);
        document.getElementById('analytics-content').innerHTML = 
            '<div class="loading">Error loading analytics data</div>';
    }
}

// Make functions global for onclick handlers
window.editKbEntry = editKbEntry;
window.deleteKbEntry = deleteKbEntry;
window.openTrainModal = openTrainModal;

