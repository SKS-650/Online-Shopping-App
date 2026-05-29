# Quick Start Setup Guide

## Installation & Setup Instructions

### Prerequisites
- Python 3.11 or higher
- pip package manager
- Virtual environment tool
- Git (optional)

---

## Step-by-Step Setup

### 1. **Create Virtual Environment**

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### 2. **Install Dependencies**

```bash
pip install -r requirements.txt
```

**Key Packages Installed:**
- Django 5.2+
- django-allauth (authentication)
- django-crispy-forms (form rendering)
- crispy-bootstrap5 (Bootstrap integration)
- django-filter (product filtering)
- requests (HTTP requests for payment gateways)
- whitenoise (static file serving)

---

### 3. **Database Setup**

```bash
# Apply migrations
python manage.py migrate

# Create superuser (admin account)
python manage.py createsuperuser
# Follow prompts: username, email, password (choose strong password)

# Optional: Create some test data
python manage.py loaddata # If fixtures are provided
```

---

### 4. **Static Files**

```bash
# Collect static files
python manage.py collectstatic --noinput
```

This command gathers all CSS, JavaScript, images into the static files directory.

---

### 5. **Run Development Server**

```bash
python manage.py runserver
```

**Output:**
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

Open your browser and go to: **http://127.0.0.1:8000/**

---

## Admin Access

1. Go to: http://127.0.0.1:8000/admin/
2. Login with superuser credentials (from step 3)
3. You can now:
   - Create and manage products
   - Create and manage coupons
   - View orders and payments
   - Manage users and permissions

---

## Testing the Features

### Test Creating a Coupon
1. Login to admin (/admin/)
2. Go to Coupons section
3. Click "Add Coupon"
4. Create a coupon:
   - Code: `SAVE20`
   - Discount Type: Percentage
   - Value: 20
   - Min Order Amount: 500
   - Max Uses: 50
   - Valid From: Today
   - Valid To: 30 days from now
   - Is Active: ✓ Checked

### Test Shopping & Checkout
1. Logout from admin (or use incognito window)
2. Browse products: http://127.0.0.1:8000/
3. Add products to cart
4. Go to cart and apply coupon code: `SAVE20`
5. Click "Proceed to Checkout"
6. Select delivery address (or create new)
7. Verify coupon discount is applied
8. Select payment method:
   - **PhonePe**: Shows test payment form
   - **eSewa**: Shows test payment form
   - **COD**: Directly creates confirmed order

### Test Admin Dashboard
1. Login as superuser
2. Go to: http://127.0.0.1:8000/orders/admin-dashboard/
3. View sales metrics and charts
4. See top products and coupons

---

## Configuration (Optional)

### Environment Variables (.env)

Create a `.env` file in the project root:

```env
SECRET_KEY=your-random-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
EMAIL_HOST_USER=your-gmail@gmail.com
EMAIL_HOST_PASSWORD=your-app-specific-password
```

**Note:** For production, set `DEBUG=False` and use strong SECRET_KEY.

---

## Email Configuration (Gmail)

1. Go to: https://myaccount.google.com/security
2. Enable "Less secure app access" OR
3. Use "App Passwords" (recommended) if 2FA is enabled
4. Copy the app password to `.env` as `EMAIL_HOST_PASSWORD`

---

## Common Commands

```bash
# Create new migrations after model changes
python manage.py makemigrations

# Apply pending migrations
python manage.py migrate

# Create a superuser
python manage.py createsuperuser

# Run Django system checks
python manage.py check

# Collect static files (before production)
python manage.py collectstatic

# Start development server
python manage.py runserver

# Interactive Python shell with Django context
python manage.py shell

# Backup database
# SQLite: Copy db.sqlite3 file

# Clear cache
python manage.py clearcache
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution:** 
1. Make sure virtual environment is activated
2. Run: `pip install -r requirements.txt`

### Issue: Migrations not applied
**Solution:**
```bash
python manage.py migrate --run-syncdb
```

### Issue: Static files not loading
**Solution:**
```bash
python manage.py collectstatic --clear --noinput
```

### Issue: Cannot login to admin
**Solution:**
```bash
python manage.py changepassword <username>
# Then try login again
```

### Issue: Port 8000 already in use
**Solution:**
```bash
python manage.py runserver 8080
# Runs on port 8080 instead
```

### Issue: Database locked (SQLite)
**Solution:**
1. Ensure no other process is using the database
2. Restart the development server
3. Consider switching to PostgreSQL for concurrent access

---

## Project Structure

```
online_shop/
├── manage.py              # Django management commands
├── db.sqlite3             # Database file
├── requirements.txt       # Python dependencies
├── config/                # Main project settings
│   ├── settings.py        # Django configuration
│   ├── urls.py            # Main URL routing
│   ├── wsgi.py            # WSGI application (production)
│   └── asgi.py            # ASGI application (async)
├── cart/                  # Shopping cart app
├── products/              # Product catalog app
├── orders/                # Order management app
├── payments/              # Payment processing app
├── coupons/               # Coupon system app
├── users/                 # User management app
├── wishlist/              # Wishlist app
├── admin_dashboard/       # Analytics dashboard app
├── notifications/         # Notification system app
├── templates/             # HTML templates (all apps)
│   ├── base.html
│   ├── cart/
│   ├── products/
│   ├── orders/
│   ├── payments/
│   ├── coupons/
│   ├── users/
│   ├── wishlist/
│   └── emails/            # Email templates
├── static/                # CSS, JS, Images
│   ├── css/
│   ├── js/
│   └── images/
├── media/                 # User uploads (avatars, products)
└── staticfiles/           # Collected static files (production)
```

---

## Next Steps

1. **Read PROJECT_DOCUMENTATION.md** for detailed feature overview
2. **Explore Admin Panel** to manage products and coupons
3. **Test Payment Integration** with test credentials
4. **Customize Settings** in `config/settings.py` as needed
5. **Deploy** when ready for production

---

## For Production Deployment

Before deploying to production:

1. **Update Settings:**
   - Set `DEBUG = False`
   - Use environment variables for secrets
   - Configure `ALLOWED_HOSTS`

2. **Database:**
   - Upgrade to PostgreSQL or MySQL
   - Set up database backups

3. **Static Files:**
   - Use CDN like AWS S3 or Cloudflare
   - Or use WhiteNoise (already configured)

4. **Web Server:**
   - Use Gunicorn or uWSGI
   - Configure Nginx/Apache reverse proxy

5. **Security:**
   - Enable HTTPS/SSL certificate
   - Set `SECURE_SSL_REDIRECT = True`
   - Configure CORS if needed

6. **Email:**
   - Use production email service (SendGrid, AWS SES)
   - Configure proper email templates

7. **Monitoring:**
   - Set up error logging (Sentry)
   - Configure uptime monitoring
   - Set up database backups

---

## Support

For issues or questions, refer to:
- **PROJECT_DOCUMENTATION.md** - Full feature documentation
- **Django Docs:** https://docs.djangoproject.com/
- **Bootstrap Docs:** https://getbootstrap.com/docs/
- **Payment Gateway Docs:** eSewa & PhonePe documentation

---

**Happy Shipping! 🚀**

