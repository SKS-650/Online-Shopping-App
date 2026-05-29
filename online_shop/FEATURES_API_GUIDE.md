# Features & API Reference

## Complete API Reference & Feature Guide

---

## 🛍️ PRODUCT MANAGEMENT

### Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|----------------|
| GET | `/` | Homepage with featured products | No |
| GET | `/shop/` | Product listing with filters | No |
| GET | `/products/<slug>/` | Product detail page | No |
| POST | `/products/search/` | Search products | No |

### Product Filtering

**Query Parameters:**
- `category=<slug>` - Filter by category
- `min_price=<amount>` - Minimum price filter
- `max_price=<amount>` - Maximum price filter
- `rating=<stars>` - Filter by rating (1-5)
- `search=<term>` - Search in product name, description

**Example:**
```
/shop/?category=electronics&min_price=1000&max_price=50000
```

### Product Features

✅ Multiple images per product
✅ Detailed description and specifications
✅ Price and discounted price
✅ Stock availability status
✅ Average rating (calculated from reviews)
✅ Product variants (size, color, etc.)
✅ Review count and customer feedback
✅ "Add to Cart" and "Add to Wishlist" buttons

---

## 🛒 SHOPPING CART

### Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|----------------|
| GET | `/cart/` | View cart details | Yes |
| POST | `/cart/add/<product_id>/` | Add item to cart | Yes |
| POST | `/cart/remove/<product_id>/` | Remove from cart | Yes |
| POST | `/cart/apply-coupon/` | Apply coupon (AJAX) | Yes |
| POST | `/cart/remove-coupon/` | Remove coupon | Yes |

### Cart Item Properties

```json
{
  "product_id": 1,
  "product_name": "Laptop",
  "quantity": 1,
  "unit_price": 50000,
  "subtotal": 50000,
  "image": "url/to/image.jpg",
  "variant": "Black - 16GB RAM"
}
```

### Pricing Calculation

```
Subtotal = Sum(product_price × quantity)
Discount = Coupon discount amount (if applied)
Shipping = 100 (flat rate)
Total = Subtotal - Discount + Shipping
```

### Cart Features

✅ Persist cart to database
✅ Real-time quantity updates
✅ Real-time total calculation
✅ Stock validation before checkout
✅ Coupon application with live discount
✅ Remove individual items
✅ Cart count badge in navbar

---

## 🎟️ COUPON SYSTEM

### Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|----------------|
| GET | `/coupons/` | Browse all active coupons | No |
| POST | `/cart/apply-coupon/` | Apply coupon to cart | Yes |
| POST | `/cart/remove-coupon/` | Remove coupon from cart | Yes |
| POST | `/api/validate-coupon/` | Validate coupon code | No |

### Coupon Validation Rules

A coupon is valid when:
- ✅ Status is "Active" (is_active=True)
- ✅ Current date is between valid_from and valid_to dates
- ✅ Usage count < Max uses limit
- ✅ Order amount >= Minimum order amount

### Coupon Application Flow

```javascript
1. User enters coupon code in cart
2. AJAX request sent to /cart/apply-coupon/
3. Server validates coupon server-side
4. If valid: Apply discount, return new total
5. If invalid: Return error message
6. Frontend updates cart total in real-time
```

### Coupon Model Fields

```python
{
    "code": "SAVE20",
    "discount_type": "percentage",  # or "fixed_amount"
    "value": 20,                     # 20% or Rs. 20
    "min_order_amount": 500,         # Minimum cart total
    "max_uses": 50,                  # Total usage limit
    "used_count": 12,                # Currently used
    "valid_from": "2025-01-01",
    "valid_to": "2025-12-31",
    "is_active": true,
    "created_at": "2025-01-01T00:00:00Z",
    "updated_at": "2025-01-15T10:30:00Z"
}
```

### Admin Coupon Management

**Create Coupon (/admin/coupons/coupon/add/):**
1. Enter coupon code (auto uppercase)
2. Choose discount type (% or fixed amount)
3. Set discount value
4. Set validity dates
5. Set min order amount
6. Set max usage limit
7. Mark as active
8. Click Save

**Features:**
- Bulk activate/deactivate coupons
- View usage statistics
- Search by code
- Filter by active status
- Auto-calculate remaining uses (max_uses - used_count)

---

## 📦 ORDER MANAGEMENT

### Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|----------------|
| GET | `/orders/checkout/` | Checkout page | Yes |
| POST | `/orders/checkout/` | Create order | Yes |
| GET | `/orders/my-orders/` | Order history | Yes |
| GET | `/orders/my-orders/<order_number>/` | Order detail | Yes |
| POST | `/orders/my-orders/<order_number>/cancel/` | Cancel order | Yes |
| GET | `/orders/admin-dashboard/` | Analytics dashboard | Staff |

### Order Checkout Flow

```
Step 1: Add items to cart → /cart/
Step 2: Proceed to checkout → /orders/checkout/
Step 3: Select delivery address (or create new)
Step 4: Apply coupon (optional)
Step 5: Review order summary
Step 6: Click "Place Order" → Create Order record
Step 7: Redirect to payment selection → /payments/initiate/<order_id>/
```

### Order Model Fields

```python
{
    "order_number": "ORD-20250226-00001",
    "user_id": 5,
    "shipping_address_id": 3,
    "subtotal": 50000,              # Sum of item prices
    "discount_amount": 10000,       # Coupon discount
    "shipping_cost": 100,
    "total_amount": 40100,          # Final total
    "coupon_id": 2,
    "coupon_code": "SAVE20",
    "status": "pending",            # pending/confirmed/shipped/delivered/cancelled
    "notes": "Leave at door",
    "created_at": "2025-02-26T10:30:00Z",
    "updated_at": "2025-02-26T10:35:00Z"
}
```

### Order Status Workflow

```
PENDING
  ↓ (Payment successful or COD selected)
CONFIRMED
  ↓ (Order packed and shipped)
SHIPPED
  ↓ (Order in delivery)
DELIVERED
  ↓
COMPLETED

OR

Any Status → CANCELLED (user initiated or admin)
  ↓ (Stock restored)
```

### Order Cancellation

When customer cancels order:
1. Order status → "cancelled"
2. Order item quantities restored to product stock
3. Notification sent to customer (optional)
4. Order remains in history for reference

### Order Confirmation Email

**Triggered:** On order creation (after checkout)
**Recipients:** Customer email address
**Contains:**
- Order number
- Order date
- Items (product name, quantity, price)
- Subtotal and discount
- Shipping address
- Total amount
- Payment instructions

**Status:** Best-effort (doesn't block checkout if email fails)

---

## 💳 PAYMENT INTEGRATION

### Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|----------------|
| GET | `/payments/initiate/<order_id>/` | Payment method selection | Yes |
| POST | `/payments/esewa/<order_id>/` | eSewa payment form | Yes |
| GET | `/payments/esewa/success/` | eSewa success callback | No |
| GET | `/payments/esewa/failure/` | eSewa failure callback | No |
| POST | `/payments/phonepe/<order_id>/` | PhonePe payment form | Yes |
| GET | `/payments/phonepe/success/` | PhonePe success callback | No |
| GET | `/payments/phonepe/failure/` | PhonePe failure callback | No |

### Payment Method Selection

**UI:** 3 cards displayed
```
┌─────────────┐ ┌──────────────┐ ┌──────────────┐
│   eSewa     │ │   PhonePe    │ │   COD        │
│ (Wallet)    │ │ (Wallet)     │ │ (Pay Later)  │
└─────────────┘ └──────────────┘ └──────────────┘
```

**Click Behavior:**
- eSewa/PhonePe: Form auto-submits to external gateway
- COD: Creates Payment record with status "completed"

### eSewa Payment Flow

```
1. User clicks eSewa card
2. /payments/esewa/<order_id>/ renders hidden form
3. Form auto-submits to eSewa test server
4. User enters test credentials (provided by eSewa)
5. eSewa redirects to success/failure callback
6. Callback updates payment status and order status
7. User redirected to order detail page
```

**Test Credentials (provided):**
```
Merchant Code: EPAYTEST
Account: Any test account
Amount: Any amount
```

### PhonePe Payment Flow

**Similar to eSewa:**
1. Redirects to PhonePe sandbox
2. Processes payment
3. Returns with callback
4. Updates order status

### Cash on Delivery (COD)

```
1. User selects COD
2. Payment record created with:
   - gateway: "COD"
   - status: "pending"
   - No external redirect
3. Order can be confirmed immediately
4. Admin confirms payment upon delivery
```

### Payment Verification

**Success Callback Process:**
```python
1. Receive callback from payment gateway
2. Validate transaction ID
3. Verify amount matches order total
4. Update Payment model: status = "completed"
5. Update Order model: status = "confirmed"
6. Send order confirmation email
7. Redirect to order detail page
```

**Failure Callback Process:**
```python
1. Receive failure notification
2. Update Payment model: status = "failed"
3. Keep Order status as "pending"
4. Show error message to user
5. Allow retry from payment selection page
```

### Payment Model Fields

```python
{
    "id": 1,
    "order_id": 1,
    "gateway": "esewa",             # esewa/phonepe/cod
    "status": "completed",          # pending/completed/failed
    "amount": 40100,
    "transaction_id": "TXN12345678",
    "gateway_response": {...},      # Full response from gateway
    "created_at": "2025-02-26T10:35:00Z",
    "updated_at": "2025-02-26T10:40:00Z"
}
```

---

## 👤 USER MANAGEMENT

### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET/POST | `/accounts/login/` | User login |
| GET/POST | `/accounts/signup/` | User registration |
| GET | `/accounts/logout/` | User logout |
| POST | `/accounts/password/reset/` | Password reset email |
| GET | `/users/profile/` | User profile (authenticated) |
| GET/POST | `/users/addresses/` | Manage addresses |

### User Profile Fields

```python
{
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "phone": "+977-1234567890",
    "date_of_birth": "1990-05-15",
    "avatar": "url/to/avatar.jpg",
    "is_staff": false,
    "is_superuser": false,
    "date_joined": "2025-01-01T00:00:00Z",
    "last_login": "2025-02-26T10:30:00Z"
}
```

### Address Management

**Create Address (/users/addresses/create/):**
```python
{
    "street": "123 Main Street",
    "city": "Kathmandu",
    "state": "Bagmati",
    "postal_code": "44600",
    "is_default": true
}
```

**Use Address at Checkout:**
1. Go to /orders/checkout/
2. Your addresses are pre-loaded
3. Select default or choose different
4. Confirm checkout with selected address

---

## 📊 ADMIN DASHBOARD

### Endpoint

```
GET /orders/admin-dashboard/
    (requires: staff login)
    (alternative: /admin-dashboard/)
```

### Dashboard Metrics

**1. Total Orders**
- Count of all orders (any status)
- Displayed as large number

**2. Total Revenue**
- Sum of all order total_amount fields
- Formatted with thousands separator
- Currency symbol (Rs.) included

**3. Pending Orders**
- Count of orders with status = "pending"
- Orders awaiting payment/confirmation

**4. Confirmed Orders**
- Count of orders with status = "confirmed"
- Orders ready for shipment

**5. Orders Chart (Last 7 Days)**
```
Chart Type: Line Graph
Data: Order count per day
Period: Last 7 calendar days
Interactivity: Hover tooltip shows daily count
Library: Chart.js
```

**6. Top 6 Products**
```javascript
[
  {
    "product_name": "MacBook Pro",
    "quantity_sold": 45
  },
  {
    "product_name": "Gaming Laptop",
    "quantity_sold": 38
  },
  // ... 4 more products
]
```

**7. Top 6 Coupons**
```javascript
[
  {
    "code": "SAVE20",
    "used_count": 23
  },
  {
    "code": "NEWYEAR",
    "used_count": 18
  },
  // ... 4 more coupons
]
```

### Dashboard Code Access

**View:** `admin_dashboard/views.py` - `dashboard_view()`
**URL:** `admin_dashboard/urls.py`
**Template:** `admin_dashboard/dashboard.html`

---

## 🎨 WISHLIST

### Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|----------------|
| GET | `/wishlist/` | View wishlist items | Yes |
| POST | `/wishlist/toggle/<product_id>/` | Add/remove from wishlist | Yes |
| POST | `/wishlist/add-to-cart/<product_id>/` | Move to cart | Yes |

### Wishlist Features

✅ Add products with one click
✅ View all wishlist items in one page
✅ Move items to cart
✅ Remove items from wishlist
✅ Wishlist count in navbar badge
✅ Many-to-many relationship (product can be in many wishlists)

---

## 🎭 THEMING & STYLING

### Color Scheme

```css
/* Primary Colors */
--bs-primary: #7c3aed          /* Purple main */
--bs-primary-hover: #6f42c1    /* Darker purple */

/* Light Theme */
--bg-light: #f9f7ff
--text-light: #333333

/* Dark Theme */
--bg-dark: #0f0f0f
--text-dark: #f5f5f5

/* Accents */
--bs-warning: #7c3aed          /* Changed from yellow to purple */
--bs-secondary: #a78bfa        /* Light purple */
```

### Theme Toggle

**Location:** Navbar > Moon icon (top-right)
**Data Attribute:** `html[data-bs-theme="dark"]`
**Local Storage:** Persists user preference
**Automatic:** Media query fallback to system preference

### Responsive Breakpoints

```
xs: < 576px     (Mobile phones)
sm: ≥ 576px     (Large phones, small tablets)
md: ≥ 768px     (Tablets)
lg: ≥ 992px     (Small desktops)
xl: ≥ 1200px    (Large desktops)
xxl: ≥ 1400px   (Extra large screens)
```

---

## 🔐 SECURITY & VALIDATION

### Form Validation

**Client-Side:**
- HTML5 validation (email, number, required)
- JavaScript checks before submission

**Server-Side:**
- Form validation in views
- Model validation in models.py
- Custom validators for business logic

### Examples

**Coupon Validation:**
```python
if not coupon.is_active:
    raise ValidationError("Coupon is inactive")
if today > coupon.valid_to:
    raise ValidationError("Coupon expired")
if coupon.used_count >= coupon.max_uses:
    raise ValidationError("Coupon usage limit exceeded")
if cart_total < coupon.min_order_amount:
    raise ValidationError("Order amount below minimum")
```

**Order Validation:**
```python
if not cart_items:
    raise ValidationError("Cart is empty")
if not address:
    raise ValidationError("Must select delivery address")
for item in cart_items:
    if item.quantity > item.product.stock:
        raise ValidationError(f"{item.product} out of stock")
```

### CSRF Protection

All forms include CSRF token:
```html
{% csrf_token %}
```

### SQL Injection Prevention

Django ORM prevents SQL injection:
```python
# Safe (uses parameterized queries)
Product.objects.filter(slug=user_input)

# Unsafe (never do this)
Product.objects.raw(f"SELECT * FROM products WHERE slug='{user_input}'")
```

---

## 📧 EMAIL TEMPLATES

### Templates Paths

```
templates/emails/
├── order_confirmation.html      # Order created
├── payment_success.html         # Payment received
├── password_reset_email.html    # Password reset
```

### Email Context Variables

**Order Confirmation:**
```python
{
    "order_number": "ORD-20250226-00001",
    "customer_name": "John Doe",
    "items": [
        {
            "product_name": "Laptop",
            "quantity": 1,
            "price": "50,000"
        }
    ],
    "subtotal": "50,000",
    "discount": "10,000",
    "shipping": "100",
    "total": "40,100",
    "address": "123 Main St, Kathmandu",
    "order_date": "Feb 26, 2025"
}
```

---

## 🧪 TESTING GUIDES

### Test Coupon Creation
```bash
1. Go to /admin/ → Login
2. Go to Coupons
3. Click "Add Coupon"
4. Fill details:
   - Code: TEST50
   - Type: Percentage
   - Value: 50
   - Min Order: 100
   - Max Uses: 1000
   - Valid To: Dec 31, 2025
5. Save and test in cart
```

### Test Payment
```bash
1. Add items to cart (subtotal > 500)
2. Go to checkout
3. Select address
4. Click "Place Order"
5. Select payment method:
   - eSewa/PhonePe: Redirects to test form
   - COD: Instant confirmation
6. Check admin dashboard for new order
```

### Test Admin Dashboard
```bash
1. Create 3-5 orders (with different dates)
2. Go to /orders/admin-dashboard/
3. Verify:
   - Total orders count matches
   - Revenue is sum of totals
   - Chart shows orders by day
   - Top products list shows
   - Top coupons list shows
```

---

**Version:** 2.0  
**Last Updated:** February 26, 2025  
**Status:** Production Ready

