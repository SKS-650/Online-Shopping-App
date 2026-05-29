# Password Reset Setup Guide - ShopNepal

## Overview
ShopNepal now supports full password reset functionality with email notifications. Users can request a password reset, receive an email link, and create a new password securely.

## Features
✅ Password reset request form
✅ Secure email link with token validation
✅ Beautiful password reset templates
✅ Email notifications via Gmail SMTP
✅ 24-hour link expiration
✅ Password strength validation
✅ Success and error handling

---

## Gmail Configuration Setup

### Step 1: Enable 2-Factor Authentication on Gmail

1. Go to https://myaccount.google.com/
2. Click on **"Security"** in the left sidebar
3. Scroll down to **"2-Step Verification"**
4. Click on it and follow the prompts to enable 2FA

### Step 2: Create an App Password

1. Go to https://myaccount.google.com/apppasswords
2. Select **"Mail"** and **"Windows Computer"** (or your OS)
3. Google will generate a 16-character password
4. **Copy this password** (you'll need it)

### Step 3: Update Your .env File

Update your `.env` file with the Gmail credentials:

```env
SECRET_KEY=your-very-secret-key-change-this-in-production
DEBUG=False  # Set to False in production
DATABASE_URL=sqlite:///db.sqlite3

# Gmail Configuration
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-16-character-app-password
```

**Important:**
- `EMAIL_HOST_USER`: Your complete Gmail address (e.g., `myshop@gmail.com`)
- `EMAIL_HOST_PASSWORD`: The 16-character App Password (NOT your regular Gmail password)

### Step 4: Verify Settings.py Configuration

Your `config/settings.py` already has these settings configured:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = config('EMAIL_HOST_USER', default='')
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD', default='')
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
```

---

## Testing the Password Reset Feature

### Local Testing

1. **Start your Django development server:**
   ```bash
   python manage.py runserver
   ```

2. **Navigate to the password reset page:**
   - Login page → Click "Forgot password?"
   - Or directly visit: `http://localhost:8000/accounts/password-reset/`

3. **Enter your test email address** and submit

4. **Check your email** for the reset link

5. **Click the link** and create a new password

### Testing with Console Email Backend (Development Only)

To test without actually sending emails, add to your `.env`:

```env
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

This will print emails to the console instead of sending them.

---

## URL Routes

The following URLs are now available:

| Route | Name | Purpose |
|-------|------|---------|
| `/accounts/password-reset/` | `users:password_reset` | Request password reset |
| `/accounts/password-reset/done/` | `users:password_reset_done` | Confirmation message |
| `/accounts/password-reset-confirm/<uidb64>/<token>/` | `users:password_reset_confirm` | Reset password form |
| `/accounts/password-reset/complete/` | `users:password_reset_complete` | Success message |

---

## Email Templates

The following email templates are included:

1. **password_reset_subject.txt** - Email subject line
2. **password_reset_email.html** - Beautiful HTML email template
3. **password_reset_email.txt** - Plain text fallback

You can customize these templates in `templates/users/`

---

## Security Considerations

### Best Practices

1. **Use App Password, Not Regular Password**
   - Never use your actual Gmail password in `.env`
   - Always use the generated App Password

2. **Keep Environment Variables Secure**
   - Never commit `.env` to Git/GitHub
   - `.env` is already in `.gitignore`

3. **Token Expiration**
   - Reset tokens expire after 24 hours by default
   - Users must request a new link if their link expires

4. **Secure Passwords**
   - Password requires: 8+ characters, letters, numbers, mixed case
   - Django validates password strength automatically

5. **HTTPS in Production**
   - Always use HTTPS in production
   - Set `SECURE_SSL_REDIRECT = True` in production settings

---

## Troubleshooting

### Problem: "Authentication failed" or "Invalid credentials"

**Solution:**
- Verify you're using an App Password, not your Gmail password
- Check that 2-Factor Authentication is enabled
- Regenerate the App Password from https://myaccount.google.com/apppasswords

### Problem: Emails not sending in development

**Solution:**
```bash
# Check if email is printing to console
python manage.py shell
from django.core.mail import send_mail
send_mail('Test', 'Test message', 'noreply@shopnepal.com', ['your-email@gmail.com'])
```

### Problem: "SMTP Error: 535 Incorrect authentication data"

**Solution:**
- Verify `EMAIL_HOST_USER` is correct (entire Gmail address)
- Verify `EMAIL_HOST_PASSWORD` is the 16-character App Password
- Check that Gmail SMTP is not being blocked by your ISP or firewall

### Problem: Link not working or "Page not found"

**Solution:**
- Verify URL configuration in `users/urls.py`
- Clear browser cache and try again
- Check that Django mail backend is working (see testing section)

---

## Customization

### Changing Email Sender Name

Edit `config/settings.py`:

```python
DEFAULT_FROM_EMAIL = 'ShopNepal <noreply@shopnepal.com>'
```

### Changing Link Expiration Time

Edit `config/settings.py` (add this if not present):

```python
PASSWORD_RESET_TIMEOUT = 3600 * 24  # 24 hours in seconds
```

### Customizing Email Template

Edit `templates/users/password_reset_email.html` to match your branding.

---

## Production Deployment

### For Production:

1. Update `.env`:
   ```env
   DEBUG=False
   SECRET_KEY=your-production-secret-key
   EMAIL_HOST_USER=your-noreply-email@yourdomain.com
   EMAIL_HOST_PASSWORD=your-app-password
   ```

2. Update `config/settings.py`:
   ```python
   ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
   SECURE_SSL_REDIRECT = True
   SESSION_COOKIE_SECURE = True
   CSRF_COOKIE_SECURE = True
   ```

3. Use a production email service (SendGrid, AWS SES, etc.) for better reliability

---

## Support

For issues or questions:
- Check the Django documentation: https://docs.djangoproject.com/en/stable/topics/auth/passwords/
- Review Gmail's help: https://support.google.com/accounts/answer/185833
- Contact support: support@shopnepal.com

---

## Files Modified/Created

### New Templates
- `templates/users/password_reset_form.html`
- `templates/users/password_reset_done.html`
- `templates/users/password_reset_confirm.html`
- `templates/users/password_reset_complete.html`
- `templates/users/password_reset_email.html`
- `templates/users/password_reset_email.txt`
- `templates/users/password_reset_subject.txt`

### Modified Files
- `users/views.py` - Added password reset views
- `users/urls.py` - Added password reset URLs
- `templates/users/login.html` - Added "Forgot password?" link

---

## Version Information
- Django: 3.x+
- Python: 3.8+
- Email Backend: SMTP (Gmail)

---

**Last Updated:** February 25, 2026
