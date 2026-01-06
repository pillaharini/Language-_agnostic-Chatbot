// Login JavaScript
const API_BASE_URL = 'http://localhost:8000/api';

document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('login-form');
    const togglePassword = document.getElementById('toggle-password');
    const passwordInput = document.getElementById('password');
    const errorMessage = document.getElementById('error-message');

    // Toggle password visibility
    togglePassword.addEventListener('click', () => {
        const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
        passwordInput.setAttribute('type', type);
        
        const icon = togglePassword.querySelector('i');
        icon.classList.toggle('fa-eye');
        icon.classList.toggle('fa-eye-slash');
    });

    // Handle form submission
    loginForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;
        const rememberMe = document.getElementById('remember-me').checked;

        // Hide previous errors
        errorMessage.style.display = 'none';
        
        // Disable button
        const loginBtn = document.getElementById('login-btn');
        loginBtn.disabled = true;
        loginBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Signing in...';

        try {
            // Call backend API for authentication
            const response = await fetch(`${API_BASE_URL}/admin/login`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    username: username.trim(),
                    password: password,
                }),
            });

            let data;
            try {
                data = await response.json();
            } catch (e) {
                console.error('Failed to parse response:', e);
                throw new Error('Server error. Please try again.');
            }

            if (!response.ok) {
                console.error('Login failed:', data);
                throw new Error(data.detail || 'Invalid username or password');
            }

            // Store token and login state
            if (rememberMe) {
                localStorage.setItem('admin_token', data.access_token);
                localStorage.setItem('admin_logged_in', 'true');
                localStorage.setItem('admin_username', data.username);
            } else {
                sessionStorage.setItem('admin_token', data.access_token);
                sessionStorage.setItem('admin_logged_in', 'true');
                sessionStorage.setItem('admin_username', data.username);
            }
            
            // Redirect to admin dashboard
            window.location.href = 'admin/index.html';
        } catch (error) {
            console.error('Login error:', error);
            errorMessage.textContent = error.message || 'Login failed. Please check your credentials.';
            errorMessage.style.display = 'block';
            
            // Re-enable button
            loginBtn.disabled = false;
            loginBtn.innerHTML = '<span>Sign In</span><i class="fas fa-arrow-right"></i>';
        }
    });

    // Auto-focus username field
    document.getElementById('username').focus();
});

