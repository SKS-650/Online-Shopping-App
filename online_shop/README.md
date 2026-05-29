# 🛍️ ShopNepal - Online Shopping Application

A complete, production-ready Django e-commerce platform with integrated coupon management, multiple payment gateways, and professional admin dashboard.

![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)
![Django](https://img.shields.io/badge/Django-5.2%2B-blue)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🎯 Quick Start

**Get the app running in 5 minutes:**

```bash
# 1. Create & activate virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# or: source venv/bin/activate # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Setup database
python manage.py migrate
python manage.py createsuperuser

# 4. Run server
python manage.py runserver
# Visit http://127.0.0.1:8000/
```

**Login to Admin:** http://127.0.0.1:8000/admin/

---

## 📚 Documentation

Read the comprehensive guides:

- **[PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md)** - Complete feature overview and architecture
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Installation, configuration, and troubleshooting
- **[FEATURES_API_GUIDE.md](FEATURES_API_GUIDE.md)** - Detailed API endpoints and usage examples

---

## ✨ Key Features

### 🛒 Shopping
- **Product Catalog** – Browse, search, and filter products
- **Shopping Cart** – Persistent cart with real-time calculations
- **Wishlist** – Save favorite items for later
- **Product Reviews** – Customer ratings and feedback

### 🎟️ Promotions
- **Coupon System** – Create promotional codes with rules
- **Discount Types** – Percentage or fixed amount discounts
- **Usage Tracking** – Monitor coupon performance
- **Real-time Validation** – Live discount calculation in cart

### 💳 Payments
- **eSewa Integration** – Nepal's digital wallet
- **PhonePe Integration** – Indian payment method
- **Cash on Delivery** – Traditional payment option
- **Transaction Tracking** – Complete payment audit trail

### 📦 Orders
- **Checkout Flow** – Streamlined order creation
- **Order Tracking** – Real-time order status
- **Order History** – Customer can view all past orders
- **Email Confirmation** – Automatic order confirmation emails

### 📊 Analytics
- **Admin Dashboard** – Sales metrics and charts
- **Revenue Tracking** – Total sales and trends
- **Top Products** – Best-selling products list
- **Coupon Performance** – Track promotional effectiveness

### 🎨 User Experience
- **Responsive Design** – Mobile, tablet, desktop optimized
- **Dark Mode** – Light/dark theme toggle
- **Purple Theme** – Modern brand color scheme
- **Bootstrap 5** – Professional UI framework

### 🔐 Security
- **CSRF Protection** – Django security tokens
- **Authentication** – User login and registration
- **Authorization** – Role-based access control
- **Data Validation** – Server-side form validation

---

## 🏗️ Technology Stack

**Backend:**
- Django 5.2+
- SQLite3 (development) / PostgreSQL (production)
- Python 3.11+

**Frontend:**
- Bootstrap 5
- Chart.js (dashboard)
- Vanilla JavaScript

**Integrations:**
- django-allauth (authentication)
- django-crispy-forms (forms)
- django-jazzmin (admin interface)
- requests (HTTP client)

**Email:**
- SMTP (Gmail or custom provider)
- HTML email templates

---

## 📋 Architecture Overview

```
online_shop/
├── cart/               # Shopping cart functionality
├── coupons/            # Discount coupon system
├── products/           # Product catalog
├── orders/             # Order management
├── payments/           # Payment processing
├── users/              # User management
├── wishlist/           # Wishlist feature
├── admin_dashboard/    # Analytics dashboard
├── notifications/      # Email notifications
├── config/             # Django settings
├── templates/          # HTML templates
└── static/             # CSS, JS, images
```

---

## 🚀 Features in Detail

### Shopping Experience
1. **Browse Products** – View catalog with filters and search
2. **Add to Cart** – Select quantity and add items
3. **Apply Coupon** – Enter discount code for savings
4. **Checkout** – Select address and payment method
5. **Complete Payment** – Pay via eSewa, PhonePe, or COD
6. **Order Confirmation** – Receive email confirmation
7. **Track Order** – View order status and details

### Admin Operations
1. **Manage Products** – Create, edit, delete products
2. **Create Coupons** – Set up promotional discounts
3. **Process Orders** – Update order status
4. **View Analytics** – Check sales and revenue
5. **Manage Users** – Handle customer accounts
6. **Track Payments** – Monitor transactions

---

## 📊 Database Models

**Core Models:**
- **User/Profile** – Customer accounts with addresses
- **Product** – Product catalog with variants
- **Cart/CartItem** – Shopping cart with items
- **Order/OrderItem** – Order records with details
- **Payment** – Payment transaction records
- **Coupon** – Promotional discount codes
- **Wishlist** – Saved products

---

## 🔄 Order Processing Flow

```
Customer Browsing
        ↓
Add to Cart
        ↓
Apply Coupon (optional)
        ↓
Checkout (select address)
        ↓
Create Order
        ↓
Select Payment Method (eSewa/PhonePe/COD)
        ↓
Process Payment
        ↓
Order Confirmation
        ↓
Admin Processes & Ships Order
        ↓
Customer Receives & Completes
```

---

## 💳 Supported Payment Methods

### 1. **eSewa** (Digital Wallet)
- Nepal's most popular payment method
- Instant payment processing
- Test credentials provided
- Real-time transaction verification

### 2. **PhonePe** (Digital Wallet)
- Indian digital payment method
- Sandbox environment ready
- Secure transaction handling
- Scalable to live production

### 3. **Cash on Delivery (COD)**
- Pay when order arrives
- No external integration needed
- Best for local areas
- Admin confirms on delivery

---

## 🎟️ Coupon Management

**Create Coupons:**
- Set discount code
- Choose percentage or fixed amount
- Define validity dates
- Set minimum order amount
- Limit usage per coupon
- Track usage statistics

**Customer Benefits:**
- Browse available coupons
- Copy coupon code with one-click
- Apply at cart with live discount
- See savings before payment

**Real-time Validation:**
- Server-side security (cannot be bypassed)
- AJAX-based application
- Instant discount calculation
- Automatic usage tracking

---

## 📊 Admin Dashboard

**Location:** `/orders/admin-dashboard/`

**Metrics Displayed:**
- Total Orders – Lifetime count
- Total Revenue – Sum of all sales
- Pending Orders – Awaiting payment
- Confirmed Orders – Ready to ship
- 7-Day Orders Chart – Sales trend visualization
- Top 6 Products – Best sellers by volume
- Top 6 Coupons – Most used promotional codes

**Interactive Features:**
- Chart.js line graph with hover tooltips
- Real-time metric updates
- Sortable product/coupon lists
- Staff-only access

---

## 🔐 Security Features

✅ **Authentication** – Django user authentication with sessions
✅ **CSRF Protection** – Django CSRF tokens on all forms
✅ **SQL Injection Prevention** – Django ORM with parameterized queries
✅ **XSS Protection** – Template auto-escaping enabled
✅ **Authorization** – Login & staff-only decorators
✅ **Password Security** – Django password hashers
✅ **Data Validation** – Server-side validation on all inputs
✅ **HTTPS Ready** – Configured for SSL/TLS
✅ **Session Management** – Secure session backend

---

## 🧪 Testing the Features

### 1. Test Coupons
```
1. Go to /admin/ and create a coupon
   Code: SAVE20, Discount: 20%, Min: Rs.500
2. Add products to cart (total > Rs.500)
3. Apply coupon at /cart/
4. See discount calculated instantly
```

### 2. Test Payments
```
1. Complete checkout with address selection
2. Order is created → redirect to payment page
3. Select payment method:
   - eSewa: Redirects to test gateway
   - PhonePe: Redirects to test gateway
   - COD: Instant confirmation
4. Check /admin/ → Orders to verify
```

### 3. Test Dashboard
```
1. Create 3-5 test orders
2. Go to /orders/admin-dashboard/
3. View metrics, charts, top products
```

### 4. Test Dark Mode
```
1. Click moon icon (top-right navbar)
2. Theme switches to dark
3. All elements remain visible
4. Toggle back to light mode
```

---

## 📦 Installation & Requirements

**System Requirements:**
- Python 3.11 or higher
- pip package manager
- Virtual environment (recommended)
- 500MB disk space minimum

**Python Packages:**
- Django 5.2+
- django-allauth
- django-crispy-forms
- crispy-bootstrap5
- django-filter
- requests
- whitenoise

**See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed installation steps.**

---

## 🌐 Browser Support

- ✅ Chrome/Chromium (latest)
- ✅ Firefox (latest)
- ✅ Safari (latest)
- ✅ Edge (latest)
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

---

## 📞 Configuration

### Email Setup (Gmail)
```
1. Enable Less Secure Apps OR use App Passwords
2. Update .env file:
   EMAIL_HOST_USER=your-gmail@gmail.com
   EMAIL_HOST_PASSWORD=your-app-password
```

### Payment Gateway Credentials
```
Update in config/settings.py:
1. eSewa merchant code and callback URL
2. PhonePe merchant ID and API key
3. Testing with provided test credentials
```

### Database
```
Development: SQLite3 (default)
Production: PostgreSQL or MySQL (recommended)
```

---

## 🚀 Deployment Guide

**Before going live:**

1. Set `DEBUG = False` in settings
2. Configure `ALLOWED_HOSTS` with your domain
3. Update `SECRET_KEY` to strong value
4. Switch to PostgreSQL for production
5. Set up SSL/HTTPS certificate
6. Configure email provider (SendGrid, AWS SES)
7. Update payment gateway to live credentials
8. Set up proper static files serving
9. Configure backups and monitoring
10. Test thoroughly before launch

**See [SETUP_GUIDE.md](SETUP_GUIDE.md) for production deployment checklist.**

---

## 📖 Full Documentation

| Document | Purpose |
|----------|---------|
| [PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md) | Complete feature overview, architecture, workflows |
| [SETUP_GUIDE.md](SETUP_GUIDE.md) | Installation, configuration, troubleshooting, deployment |
| [FEATURES_API_GUIDE.md](FEATURES_API_GUIDE.md) | Detailed API endpoints, request/response examples, validation rules |
| [README.md](README.md) | Quick start and overview (this file) |

---

## 🔗 Useful URLs (Development)

```
Home                    http://127.0.0.1:8000/
Shop                    http://127.0.0.1:8000/shop/
Cart                    http://127.0.0.1:8000/cart/
Coupons                 http://127.0.0.1:8000/coupons/
Wishlist                http://127.0.0.1:8000/wishlist/
Checkout                http://127.0.0.1:8000/orders/checkout/
My Orders               http://127.0.0.1:8000/orders/my-orders/
Dashboard               http://127.0.0.1:8000/orders/admin-dashboard/
Admin Panel             http://127.0.0.1:8000/admin/
Login                   http://127.0.0.1:8000/accounts/login/
Register                http://127.0.0.1:8000/accounts/signup/
Profile                 http://127.0.0.1:8000/users/profile/
```

---

## 💡 Project Highlights

✨ **Complete E-Commerce Solution**
- Everything needed for online shopping
- Professional admin interface
- Real-world payment integration

✨ **Production Ready**
- Security best practices implemented
- Error handling and validation
- Database-backed persistence
- Email notifications

✨ **Easy to Customize**
- Clear code structure
- Modular Django apps
- Extensible design
- Well-documented

✨ **Modern Tech Stack**
- Latest Django framework
- Bootstrap 5 UI
- Chart.js analytics
- Responsive design

---

## 🤝 Support & Community

**For issues, questions, or customizations:**
1. Check documentation files (see above)
2. Review Django official docs: https://docs.djangoproject.com/
3. Check Bootstrap docs: https://getbootstrap.com/
4. Review payment gateway docs: eSewa & PhonePe

---

## 📝 License

This project is provided as-is for educational and commercial use.

---

## ✅ Checklist for Getting Started

- [ ] Read this README
- [ ] Follow [SETUP_GUIDE.md](SETUP_GUIDE.md) to install
- [ ] Create superuser and login to admin
- [ ] Create a test coupon
- [ ] Add some test products
- [ ] Test the checkout and payment flow
- [ ] Check admin dashboard
- [ ] Read [FEATURES_API_GUIDE.md](FEATURES_API_GUIDE.md) for details
- [ ] Customize settings as needed
- [ ] Deploy when ready

---

## 🎉 You're All Set!

The application is fully functional and ready to use. All features are implemented and tested.

**Start by visiting:** http://127.0.0.1:8000/

---

**Made with ❤️ using Django**

**Last Updated:** February 26, 2025  
**Version:** 2.0  
**Status:** Production Ready ✅

