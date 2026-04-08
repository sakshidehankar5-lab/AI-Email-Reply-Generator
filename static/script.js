/**
 * JavaScript for AI Email Reply Generator
 * Handles user interactions and AJAX requests
 */

// DOM Elements
const emailInput = document.getElementById('emailInput');
const languageSelect = document.getElementById('languageSelect');
const toneSelect = document.getElementById('toneSelect');
const lengthSelect = document.getElementById('lengthSelect');
const countSelect = document.getElementById('countSelect');
const generateBtn = document.getElementById('generateBtn');
const loadingIndicator = document.getElementById('loadingIndicator');
const replySection = document.getElementById('replySection');
const repliesGrid = document.getElementById('repliesGrid');
const notification = document.getElementById('notification');
const darkModeToggle = document.getElementById('darkModeToggle');

// Dark Mode
const savedTheme = localStorage.getItem('theme') || 'light';
document.body.className = savedTheme + '-mode';
darkModeToggle.textContent = savedTheme === 'dark' ? '☀️' : '🌙';

darkModeToggle.addEventListener('click', () => {
    const currentTheme = document.body.classList.contains('dark-mode') ? 'dark' : 'light';
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    
    document.body.className = newTheme + '-mode';
    darkModeToggle.textContent = newTheme === 'dark' ? '☀️' : '🌙';
    localStorage.setItem('theme', newTheme);
});

// Event Listeners
generateBtn.addEventListener('click', generateReplies);

/**
 * Generate multiple email replies using AI
 */
async function generateReplies() {
    const emailText = emailInput.value.trim();
    const language = languageSelect.value;
    const tone = toneSelect.value;
    const length = lengthSelect.value;
    const count = parseInt(countSelect.value);
    
    // Validate input
    if (!emailText) {
        showNotification('Please enter an email to reply to', 'error');
        return;
    }
    
    // Show loading state
    generateBtn.disabled = true;
    generateBtn.textContent = `⏳ Generating ${count} Replies...`;
    loadingIndicator.style.display = 'block';
    replySection.style.display = 'none';
    repliesGrid.innerHTML = '';
    
    try {
        // Make AJAX request to backend
        const response = await fetch('/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                email_text: emailText,
                language: language,
                tone: tone,
                length: length,
                count: count
            })
        });
        
        const data = await response.json();
        
        if (data.success && data.replies) {
            // Display generated replies
            displayReplies(data.replies);
            replySection.style.display = 'block';
            showNotification(`✨ ${data.replies.length} replies generated successfully!`, 'success');
            
            // Scroll to reply section
            replySection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        } else {
            showNotification(data.error || 'Failed to generate replies', 'error');
        }
        
    } catch (error) {
        console.error('Error:', error);
        showNotification('Network error. Please try again.', 'error');
    } finally {
        // Reset button state
        generateBtn.disabled = false;
        generateBtn.textContent = '✨ Generate Replies';
        loadingIndicator.style.display = 'none';
    }
}

/**
 * Display multiple replies in cards
 */
function displayReplies(replies) {
    repliesGrid.innerHTML = '';
    
    replies.forEach((reply, index) => {
        const replyCard = document.createElement('div');
        replyCard.className = 'reply-card';
        
        replyCard.innerHTML = `
            <div class="reply-header">
                <span class="reply-number">Reply ${index + 1}</span>
                <button class="copy-btn-small" data-index="${index}">
                    📋 Copy
                </button>
            </div>
            <div class="reply-text" data-reply="${index}">${escapeHtml(reply)}</div>
        `;
        
        repliesGrid.appendChild(replyCard);
        
        // Add click event to copy button
        const copyBtn = replyCard.querySelector('.copy-btn-small');
        copyBtn.addEventListener('click', function() {
            const replyText = replyCard.querySelector('.reply-text').textContent;
            copyToClipboard(replyText, this, index);
        });
    });
}

/**
 * Copy text to clipboard
 */
function copyToClipboard(text, button, index) {
    // Try modern clipboard API first
    if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(() => {
            showCopySuccess(button, index);
        }).catch(err => {
            // Fallback to older method
            fallbackCopy(text, button, index);
        });
    } else {
        // Use fallback for older browsers
        fallbackCopy(text, button, index);
    }
}

/**
 * Fallback copy method for older browsers
 */
function fallbackCopy(text, button, index) {
    const textarea = document.createElement('textarea');
    textarea.value = text;
    textarea.style.position = 'fixed';
    textarea.style.opacity = '0';
    document.body.appendChild(textarea);
    textarea.select();
    
    try {
        document.execCommand('copy');
        showCopySuccess(button, index);
    } catch (err) {
        showNotification('Failed to copy reply', 'error');
    }
    
    document.body.removeChild(textarea);
}

/**
 * Show copy success feedback
 */
function showCopySuccess(button, index) {
    showNotification(`Reply ${index + 1} copied to clipboard!`, 'success');
    button.textContent = '✓ Copied!';
    button.classList.add('copied');
    
    setTimeout(() => {
        button.textContent = '📋 Copy';
        button.classList.remove('copied');
    }, 2000);
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

/**
 * Show notification message
 * @param {string} message - Message to display
 * @param {string} type - Notification type ('success' or 'error')
 */
function showNotification(message, type) {
    notification.textContent = message;
    notification.className = `notification ${type} show`;
    
    setTimeout(() => {
        notification.classList.remove('show');
    }, 3000);
}

// Allow Enter key to submit (with Ctrl/Cmd modifier)
emailInput.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        generateReplies();
    }
});
