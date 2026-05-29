# Password Reset - QUICK START GUIDE

Get your password reset system working in 5 minutes!

---

## Step 1: Gmail Setup (2 minutes)

### Enable 2-Factor Authentication
1. Go to: https://myaccount.google.com/security
2. Find "2-Step Verification" → Click it
3. Follow prompts to enable

### Create App Password
1. Go to: https://myaccount.google.com/apppasswords
2. Select: **Mail** → **Windows Computer**
3. **Copy the 16-character password** (you'll need this!)

---

## Step 2: Update .env File (1 minute)

Open `.env` file in your project and update:

```env
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-16-character-app-password
```

Replace:
- `your-email@gmail.com` with your actual Gmail
- `your-16-character-app-password` with the password from Step 1

**Important:** Do NOT use your regular Gmail password!

---

## Step 3: Test Email (1 minute)

Run this command:

```bash
python manage.py test_email your-email@example.com
```

Check your email inbox. You should receive a test email.

✅ If you get it → Move to Step 4
❌ If you don't → Check "Troubleshooting" section

---

## Step 4: Start Server (30 seconds)

```bash
python manage.py runserver
```

---

## Step 5: Test Password Reset (1 minute)

1. Go to: http://localhost:8000/accounts/login/
2. Click **"Forgot password?"** link
3. Enter your email address
4. Click **"Send Reset Link"**
5. Check your email for the reset link
6. Click the link in the email
7. Enter your new password
8. Click **"Reset Password"**
9. ✅ You should see a success message!

---

## 🎉 That's It!

Your password reset system is now fully functional!

---

## ❌ Troubleshooting

### Email Test Failed

**Problem:** `python manage.py test_email` doesn't send email

**Solution:**
1. Check EMAIL_HOST_USER is your full Gmail (not partial)
2. Verify EMAIL_HOST_PASSWORD is the 16-char App Password (NOT regular password)
3. Make sure 2FA is enabled on Gmail
4. Try again after 30 seconds

### Still Having Issues?

Try using console email backend for development:

1. Edit `.env`:
   ```env
   EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
   ```

2. Run server:
   ```bash
   python manage.py runserver
   ```

3. Emails will now print to console (terminal) instead of sending

4. When working, change back to SMTP in .env

---

## 📚 Need More Help?

Read the full documentation:

- **Setup Guide:** `PASSWORD_RESET_SETUP.md`
- **Implementation Summary:** `PASSWORD_RESET_SUMMARY.md`
- **Complete Checklist:** `PASSWORD_RESET_CHECKLIST.md`

---

## 🚀 Now What?

1. ✅ Test the password reset feature
2. ✅ Deploy to production
3. ✅ Celebrate your new feature! 🎉

---

**Questions?** Refer to the detailed documentation in the files listed above.

Happy coding! 💻
