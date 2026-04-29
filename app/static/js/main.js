// Main JavaScript for AI Governance System

document.addEventListener('DOMContentLoaded', function() {
    // Mobile menu toggle
    const mobileMenuToggle = document.getElementById('mobileMenuToggle');
    const navMenu = document.getElementById('navMenu');

    if (mobileMenuToggle && navMenu) {
        mobileMenuToggle.addEventListener('click', function() {
            navMenu.classList.toggle('active');
        });

        // Close mobile menu when clicking outside
        document.addEventListener('click', function(event) {
            if (!navMenu.contains(event.target) && !mobileMenuToggle.contains(event.target)) {
                navMenu.classList.remove('active');
            }
        });
    }

    // Highlight active navigation link
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-link');

    navLinks.forEach(link => {
        const href = link.getAttribute('href');
        if (href && currentPath.includes(href)) {
            link.classList.add('active');
        }
    });

    // Add loading states to forms
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function() {
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                const originalText = submitBtn.innerHTML;
                submitBtn.innerHTML = '<span class="loading"></span><span>Processing...</span>';

                // Re-enable after 10 seconds as fallback
                setTimeout(() => {
                    submitBtn.disabled = false;
                    submitBtn.innerHTML = originalText;
                }, 10000);
            }
        });
    });

    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => {
                alert.style.display = 'none';
            }, 300);
        }, 5000);
    });

    // Smooth scrolling for anchor links
    const anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
});

// Get auth token from localStorage
function getAuthToken() {
    return localStorage.getItem('access_token');
}

// Check if user is authenticated
function isAuthenticated() {
    return getAuthToken() !== null;
}

// Fetch with auth header
async function fetchWithAuth(url, options = {}) {
    const token = getAuthToken();
    const headers = {
        'Content-Type': 'application/json',
        ...options.headers
    };

    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }

    return fetch(url, {
        ...options,
        headers
    });
}

// Format percentage
function formatPercent(value) {
    return (value * 100).toFixed(2) + '%';
}

// Format number with decimals
function formatNumber(value, decimals = 2) {
    return value.toFixed(decimals);
}

// Format date
function formatDate(dateString) {
    if (!dateString) return 'N/A';
    const date = new Date(dateString);
    return date.toLocaleString();
}

// Show loading indicator
function showLoading(element) {
    if (typeof element === 'string') {
        element = document.querySelector(element);
    }
    element.innerHTML = '<span class="spinner"></span> Loading...';
}

// Show error message
function showError(element, message) {
    if (typeof element === 'string') {
        element = document.querySelector(element);
    }
    element.innerHTML = `<div class="alert alert-danger">${message}</div>`;
}

// Show success message
function showSuccess(element, message) {
    if (typeof element === 'string') {
        element = document.querySelector(element);
    }
    element.innerHTML = `<div class="alert alert-success">${message}</div>`;
}

// Debounce function
function debounce(func, delay) {
    let timeoutId;
    return function(...args) {
        clearTimeout(timeoutId);
        timeoutId = setTimeout(() => func.apply(this, args), delay);
    };
}

// Initialize tooltips (if using a tooltip library)
function initTooltips() {
    // Add tooltip initialization here if needed
}

// Clear form
function clearForm(formId) {
    const form = document.getElementById(formId);
    if (form) form.reset();
}

// Validate email
function validateEmail(email) {
    const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return regex.test(email);
}

// Copy to clipboard
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showSuccess(document.body, 'Copied to clipboard!');
    });
}

// Format prediction value
function formatPrediction(value) {
    if (value > 0.5) return 'Positive (Class 1)';
    return 'Negative (Class 0)';
}

// Get severity badge color
function getSeverityColor(severity) {
    const colors = {
        'high': '#d32f2f',
        'medium': '#f57c00',
        'low': '#1976d2'
    };
    return colors[severity] || '#999';
}

// Initialize page on load
document.addEventListener('DOMContentLoaded', function() {
    // Check authentication
    if (!isAuthenticated() && !window.location.pathname.includes('login')) {
        // Allow login page and registration
        if (!window.location.pathname.includes('register')) {
            // Uncomment to enforce login
            // window.location.href = '/login';
        }
    }
    
    // Initialize tooltips
    initTooltips();
    
    // Add any global event listeners
    document.addEventListener('click', function(e) {
        // Handle dynamic elements
    });
});

function logoutUser() {
    localStorage.removeItem('access_token');
    window.location.href = '/login';
}

function updateAuthNavigation() {
    const token = getAuthToken();
    const loginLink = document.getElementById('loginLink');
    const logoutBtn = document.getElementById('logoutBtn');
    const userBadge = document.getElementById('userBadge');
    const userBadgeText = document.getElementById('userBadgeText');

    if (loginLink && logoutBtn && userBadge) {
        if (token) {
            loginLink.style.display = 'none';
            logoutBtn.style.display = 'inline-flex';
            userBadge.style.display = 'inline-flex';
            if (userBadgeText) {
                userBadgeText.textContent = 'Loading...';
            }
            fetchWithAuth('/users/me')
                .then(res => res.json())
                .then(data => {
                    if (data.username && userBadgeText) {
                        userBadgeText.textContent = `${data.username} (${data.role})`;
                    }
                })
                .catch(() => {
                    if (userBadgeText) {
                        userBadgeText.textContent = 'User';
                    }
                });
        } else {
            loginLink.style.display = 'inline-flex';
            logoutBtn.style.display = 'none';
            userBadge.style.display = 'none';
        }
    }
}

function isProtectedPath() {
    const protectedPaths = ['/dashboard', '/prediction', '/history', '/bias-analysis', '/alerts', '/human-review', '/reports'];
    return protectedPaths.includes(window.location.pathname);
}

// Initialize page on load
document.addEventListener('DOMContentLoaded', function() {
    // Check authentication
    if (!isAuthenticated() && !window.location.pathname.includes('login')) {
        if (isProtectedPath()) {
            window.location.href = '/login';
            return;
        }
    }

    updateAuthNavigation();

    if (!isAuthenticated() && !window.location.pathname.includes('login')) {
        if (!window.location.pathname.includes('register')) {
            // In a production deployment, this should be enforced server-side as well.
        }
    }

    // Initialize tooltips
    initTooltips();
    
    // Add any global event listeners
    document.addEventListener('click', function(e) {
        // Handle dynamic elements
    });
});

// Export functions for use in templates
window.API = {
    getAuthToken,
    isAuthenticated,
    fetchWithAuth,
    formatPercent,
    formatNumber,
    formatDate,
    showLoading,
    showError,
    showSuccess,
    clearForm,
    validateEmail,
    copyToClipboard,
    formatPrediction,
    getSeverityColor,
    logoutUser
};
