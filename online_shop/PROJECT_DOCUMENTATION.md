# ShopNepal - Online Shopping App
## Comprehensive Project Documentation

---

## 📋 Project Overview

**ShopNepal** is a full-featured Django-based e-commerce platform designed to provide a complete online shopping experience. The application combines a professional customer-facing storefront with a powerful admin dashboard for store management.

**Technology Stack:**
- Backend: Django 5.2+
- Frontend: Bootstrap 5, Chart.js
- Database: SQLite3
- Payment Gateways: eSewa, PhonePe, Cash on Delivery
- Authentication: Django Allauth
- Admin Interface: Django Jazzmin (basic)

---

## 🎯 Core Features

### 1. **User Management & Authentication**
- User registration and login (email-based via Allauth)
- User profile management with avatar uploads
- Address management (multiple delivery addresses)
- Password reset functionality
- User dashboard showing order history

**Files:** `users/models.py`, `users/forms.py`, `users/views.py`, `templates/users/`

---

### 2. **Product Management**
- Browse products with categories and subcategories
- Product filtering by price range and category
- Detailed product pages with specifications
- Product ratings and reviews system
- Stock management and availability tracking
- Search functionality across products
- Product images support

**Features:**
- Discounted pricing with percentage display
- Average rating calculation
- In-stock status tracking
- Product variants support

**Files:** `products/models.py`, `products/views.py`, `products/admin.py`, `templates/products/`

---

### 3. **Shopping Cart**
- Add/remove products from cart
- Adjust product quantities
- Real-time cart total calculation
- Cart persistence (stored in database per user)
- Clear cart functionality
- Cart item display with images and pricing
- Subtotal, discounts, and final total breakdown

**Features:**
- Coupon application with live discount calculation
- Stock validation before checkout
- Cart merge on user login

**Files:** `cart/models.py`, `cart/views.py`, `cart/context_processors.py`, `templates/cart/`

---

### 4. **Wishlist**
- Add/remove products from wishlist
- View all wishlist items
- Move items from wishlist to cart
- Wishlist count badge in navbar
- User-specific wishlists

**Files:** `wishlist/models.py`, `wishlist/views.py`, `templates/wishlist/`

---

### 5. **Coupon System**
- Create and manage discount coupons (Admin)
- Percentage and fixed-amount discounts
- Coupon validity period management
- Usage limit per coupon
- Minimum order amount requirement
- Real-time coupon validation
- AJAX-based coupon application without page reload
- Coupon usage tracking and statistics
- Coupon listing page for customers

**Features:**
- Case-insensitive coupon codes
- Bulk activate/deactivate coupons
- View coupon usage history
- Coupon-order linking for audit trail

**Files:** `coupons/models.py`, `coupons/views.py`, `coupons/forms.py`, `coupons/admin.py`, `templates/coupons/`

---

### 6. **Order Management**
- Create orders from cart items
- Order confirmation emails with HTML templates
- Order status tracking (pending, confirmed, shipped, delivered, cancelled)
- Order history and detail views
- Order cancellation with automatic stock restoration
- Coupon linkage to orders
- Shipping cost calculation
- Order number generation

**Features:**
- Order summary with items and pricing
- Delivery address association
- Notes/special instructions support
- Email notifications on order creation

**Files:** `orders/models.py`, `orders/views.py`, `orders/admin.py`, `templates/orders/`

---

### 7. **Payment Integration**
- Multiple payment gateway support
- eSewa integration (test mode)
- PhonePe integration (test mode)
- Cash on Delivery (COD) option
- Payment status tracking
- Transaction ID recording
- Success/failure callbacks
- Payment records linked to orders

**Payment Flow:**
1. User completes checkout and creates order
2. Redirected to payment method selection page
3. Choose eSewa, PhonePe, or COD
4. External gateway redirection (for eSewa/PhonePe)
5. Return to order detail with payment confirmation
6. Order status update to "confirmed"

**Files:** `payments/models.py`, `payments/views.py`, `payments/urls.py`, `templates/payments/`

---

### 8. **Admin Dashboard**
- Overview of key metrics:
  - Total orders count
  - Total revenue
  - Pending vs confirmed orders
  - Orders chart (last 7 days)
  - Top products by sales
  - Top coupons by usage
- Interactive Chart.js visualizations
- Staff-only access (login required)
- Responsive card layout

**Access:** `/orders/admin-dashboard/` or `/admin-dashboard/`

**Files:** `admin_dashboard/views.py`, `admin_dashboard/urls.py`, `templates/admin_dashboard/`

---

### 9. **Admin Panel**
- Django Jazzmin admin interface (optional)
- Manage products, categories, users
- Process and track orders
- Create and manage coupons
- View payment records
- User and permission management
- Email address management

**Access:** `/admin/`

---

## 🛠️ Technical Features

### Database Models

**User Model** (`users/models.py`)
- Extended Django User with avatar, phone, date of birth
- Address model for multiple delivery locations

**Product Model** (`products/models.py`)
- Product name, description, pricing
- Discounted price calculation
- Stock tracking
- Category and subcategory relationships
- Image support
- Ratings and reviews

**Cart Model** (`cart/models.py`)
- User-specific cart
- Cart items with quantities
- Coupon association
- Discount tracking
- Total price calculation

**Order Model** (`orders/models.py`)
- Order number generation
- Order items linking
- Shipping address reference
- Status tracking
- Coupon linkage
- Pricing breakdown (subtotal, discount, shipping, total)

**Coupon Model** (`coupons/models.py`)
- Discount type (percentage/fixed amount)
- Validity dates
- Usage limits and tracking
- Minimum order requirement
- Active/inactive status

**Payment Model** (`payments/models.py`)
- Gateway selection (eSewa, PhonePe, COD)
- Payment status (pending, completed, failed)
- Transaction ID tracking
- Amount recorded

---

### URLs & Routing

**Customer Routes:**
- `/` - Home/product listing
- `/products/` - Product list with filters
- `/products/<slug>/` - Product detail
- `/cart/` - Shopping cart
- `/wishlist/` - User's wishlist
- `/coupons/` - Browse available coupons
- `/orders/checkout/` - Checkout page
- `/orders/my-orders/` - Order history
- `/orders/my-orders/<order_number>/` - Order detail
- `/orders/admin-dashboard/` - Analytics dashboard
- `/payments/initiate/<order_id>/` - Payment method selection
- `/payments/esewa/<order_id>/` - eSewa payment form
- `/payments/phonepe/<order_id>/` - PhonePe payment form
- `/users/login/` - Login page
- `/users/register/` - Registration page
- `/users/profile/` - User profile
- `/users/addresses/` - Address management
- `/admin/` - Django admin panel

---

## 💫 User Experience Features

### For Customers

✅ **Product Browse & Search**
- Search bar in navbar
- Category filters
- Price range filtering
- Product ratings and reviews
- Stock availability indication

✅ **Shopping Cart**
- Quick add-to-cart
- Cart badge with item count
- Quantity adjustment
- Real-time total calculation

✅ **Checkout Process**
- Saved addresses for quick selection
- Coupon code application with live discount
- Shipping cost display
- Order summary review
- Payment method selection

✅ **Order Management**
- Order confirmation email
- Track order status
- View order details and items
- Cancel orders (if pending/confirmed)

✅ **Notifications**
- Email order confirmation
- Payment status messages
- Coupon validation messages
- Stock status alerts

✅ **Theme Support**
- Light/dark mode toggle
- Responsive design (mobile, tablet, desktop)
- Smooth animations and transitions

---

### For Admin/Store Owners

✅ **Dashboard Analytics**
- Key metrics overview
- Revenue tracking
- Order volume charts
- Top products insight
- Coupon performance

✅ **Product Management**
- Create, edit, delete products
- Manage categories
- Set pricing and discounts
- Track stock levels
- Manage product images

✅ **Order Processing**
- View all orders
- Update order status
- Generate order numbers
- Process payments
- Track deliveries

✅ **Coupon Management**
- Create promotional coupons
- Set discount rules
- Define validity periods
- Track usage statistics
- Bulk operations

✅ **User Management**
- Manage customer accounts
- View user profiles
- Track customer addresses
- Monitor user activity

---

## 🔐 Security Features

✅ **Authentication**
- Django's built-in user authentication
- Session-based login
- Password hashing and validation
- Allauth for social authentication support

✅ **Authorization**
- Login required decorators
- Staff-only dashboard access
- Superuser checks for admin actions
- User-specific data access (orders, carts, wishlist)

✅ **CSRF Protection**
- Django CSRF tokens
- CSRF middleware enabled
- Form security (POST methods protected)

✅ **Data Validation**
- Form validation (server-side)
- Model validation
- Price/quantity validation
- Coupon code validation

✅ **Payment Security**
- External payment gateway integration
- Transaction ID tracking
- Payment status verification
- Secure callback handling

---

## 📧 Email System

**Configured via:**
- SMTP (Gmail or custom email service)
- HTML email templates
- Order confirmation emails
- Email templates in `templates/emails/`

**Features:**
- Automatic order confirmation on checkout
- User information included
- Item details in email
- Order number for tracking

---

## 📱 Responsive Design

- Bootstrap 5 framework
- Mobile-first approach
- Tablet optimization
- Desktop views
- Navbar with hamburger menu
- Touch-friendly buttons and forms
- Optimized images

---

## 🎨 Styling & Branding

**Color Scheme:**
- Primary: Purple (#7c3aed)
- Dark: #2c3e50
- Light backgrounds: #f9f7ff
- Accent: Light purple (#a78bfa)

**Typography:**
- Segoe UI, Tahoma, Geneva, Verdana
- Font weights: 400, 600, 700
- Responsive sizing

**Themes:**
- Light mode (default)
- Dark mode (togglable)
- Smooth transitions
- Consistent branding throughout

---

## 📊 Database Schema Overview

```
Users
├── Profile (avatar, phone, address)
└── Addresses (multiple delivery addresses)

Products
├── Category
├── SubCategory
├── Reviews
└── Images

Cart
├── CartItems (product, quantity)
└── Coupon (discount reference)

Orders
├── OrderItems (product, quantity, price)
├── Coupon (discount applied)
└── Shipping Address

Payments
├── Order reference
├── Gateway (eSewa/PhonePe/COD)
└── Status & Transaction ID

Coupons
├── Discount rules
├── Validity dates
├── Usage tracking
└── User restrictions

Wishlist
├── User reference
└── Products
```

---

## 🚀 Deployment Checklist

- [ ] Set `DEBUG = False` in production
- [ ] Configure `ALLOWED_HOSTS` with domain names
- [ ] Use environment variables for secrets
- [ ] Set up PostgreSQL/MySQL database
- [ ] Configure static files serving (WhiteNoise included)
- [ ] Set up email backend (Gmail SMTP configured)
- [ ] Configure payment gateway credentials
- [ ] Enable HTTPS/SSL
- [ ] Set up proper logging
- [ ] Configure cache (Redis recommended for Celery)

---

## 📦 Dependencies

**Core:**
- Django 5.2+
- djangorestframework
- django-filter
- django-crispy-forms
- crispy-bootstrap5

**Authentication:**
- django-allauth

**Admin:**
- django-jazzmin (optional)

**API & Utilities:**
- requests
- python-decouple

**Optional:**
- celery (async tasks)
- redis (caching, task queue)
- gunicorn (production server)
- whitenoise (static files serving)

---

## 🔄 Workflow Summary

### Customer Journey
1. **Browse** → View products, search, filter by category/price
2. **Select** → Add items to cart/wishlist
3. **Apply Coupon** → Enter discount code, see live discount
4. **Checkout** → Select address, confirm order
5. **Pay** → Choose payment method (eSewa/PhonePe/COD)
6. **Confirm** → Receive order confirmation email
7. **Track** → View order status and details

### Admin Workflow
1. **Review Dashboard** → See sales, revenue, top products
2. **Manage Products** → Add/edit product catalog
3. **Process Orders** → Update status, manage deliveries
4. **Create Coupons** → Set up promotions and discounts
5. **View Analytics** → Monitor performance metrics

---

## 📝 Future Enhancement Ideas

- Real-time chat support
- Product recommendations (AI-based)
- Multi-language support
- Inventory management automation
- Advanced analytics and reporting
- Mobile app (iOS/Android)
- Social media integration
- Subscription/recurring orders
- Gift cards and vouchers
- Loyalty program/points system
- Vendor management (multi-seller)
- Advanced shipping options (multiple couriers)
- Return/refund management
- Live notifications (WebSocket)

---

## 📞 Support & Maintenance

**Regular Tasks:**
- Monitor server logs
- Database backups
- Update dependencies
- Review and respond to user feedback
- Process and fulfill orders
- Monitor payment transactions
- Update coupon campaigns

**Security:**
- Regular security updates
- Monitor for vulnerabilities
- Review access logs
- Update payment gateway credentials periodically

---

**Project Status:** Production-Ready with Optional Customizations

**Last Updated:** February 26, 2026

