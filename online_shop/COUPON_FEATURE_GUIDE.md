# Coupon Feature Integration Guide

## Overview
The Online Shopping App now has a fully integrated coupon management system that allows customers to apply discount codes at checkout and admins to create and manage promotions.

## Features Implemented

### 1. **Coupon Model** (`coupons/models.py`)
- **Discount Types**: Percentage (%) or Fixed Amount (Rs.)
- **Validation**: Automatic validity checking (active status, expiry date, usage limits)
- **Minimum Order**: Coupons can have a minimum purchase requirement
- **Usage Tracking**: Tracks how many times a coupon has been used
- **Date Range**: Set validity period for each coupon

### 2. **Admin Interface** (`coupons/admin.py`)
Administrators can:
- Create and manage coupons
- View coupon validity status (Valid ✅, Expired ⏰, Usage Limit ❌, etc.)
- Filter by discount type, active status, and date range
- Search by coupon code
- Bulk activate/deactivate coupons
- Monitor coupon statistics (usage count, remaining uses)

**Access**: Navigate to `/admin/coupons/coupon/`

### 3. **Cart Integration**
- **Cart Model**: Now stores applied coupon reference
- **Cart Features**:
  - Apply coupon from cart detail page
  - Remove coupon from cart
  - Display discount amount in cart summary
  - Calculate final total with discount

**Cart Detail Page**: `{% url 'cart:cart_detail' %}`

### 4. **Checkout Integration**
- Pre-applied coupons from cart are automatically used
- Additional coupon can be applied at checkout
- Discount calculations displayed in order summary
- Order stores reference to applied coupon

### 5. **Coupon List Page**
- Display all active and valid coupons to customers
- Show discount details and validity period
- Copy coupon code functionality

**Access**: `/coupons/`

### 6. **API & AJAX**
- AJAX endpoint for applying coupons: `/coupons/apply/`
- Returns JSON with discount details
- Real-time validation

## Database Models

### Coupon Model
```python
Fields:
- code (CharField): Unique coupon code
- discount_type (CharField): 'percent' or 'fixed'
- discount_value (DecimalField): Discount percentage or amount
- minimum_order (DecimalField): Minimum purchase required
- max_uses (PositiveIntegerField): Total maximum uses
- used_count (PositiveIntegerField): Current usage count
- is_active (BooleanField): Enable/disable coupon
- valid_from (DateTimeField): Start validity date
- valid_to (DateTimeField): End validity date

Methods:
- is_valid(): Check if coupon is currently valid
- get_discount_amount(order_total): Calculate discount for given total
```

### Cart Model Updates
```python
- coupon (ForeignKey): Reference to applied Coupon
- discount_amount (Property): Calculate discount based on coupon
- final_total (Property): Total price after discount
```

### Order Model Updates
```python
- coupon (ForeignKey): Reference to applied Coupon (can be null)
- coupon_code (CharField): Store code for record keeping
```

## Usage Instructions

### For Customers

#### Applying a Coupon in Cart
1. Go to Cart page
2. Enter coupon code in the "Have a Coupon?" section
3. Click "Apply Coupon"
4. Discount will be applied and shown in Order Summary
5. Proceed to checkout

#### Applying a Coupon at Checkout
1. At checkout page, enter coupon code in "Apply Coupon Code" section
2. Click "Apply" button
3. Discount calculations will update in real-time
4. Complete the order

#### Viewing Available Coupons
1. Navigate to `/coupons/` or click "View Coupons" link
2. Browse all active and valid coupons
3. Copy coupon code for later use

### For Administrators

#### Creating a Coupon
1. Go to Admin Panel → Coupons
2. Click "Add Coupon"
3. Fill in details:
   - **Code**: Unique coupon identifier (e.g., "SAVE10", "NEWYEAR2024")
   - **Discount Type**: Choose 'Percentage' or 'Fixed Amount'
   - **Discount Value**: Enter amount (% or Rs.)
   - **Minimum Order**: Set minimum purchase requirement (optional)
   - **Max Uses**: Set total usage limit
   - **Active**: Check to enable coupon
   - **Valid From**: Start date and time
   - **Valid To**: End date and time
4. Save

#### Example Coupons
```
Code: WELCOME10
- Discount: 10% OFF
- Minimum Order: Rs. 500
- Valid: 30 days
- Max Uses: 100

Code: FLAT500
- Discount: Rs. 500 OFF
- Minimum Order: Rs. 2000
- Valid: 7 days
- Max Uses: 50
```

#### Managing Coupons
- **View Status**: Column shows coupon validity status with emoji indicators
- **Edit**: Click coupon to modify details
- **Deactivate**: Use admin actions to disable multiple coupons
- **Monitor Usage**: See used_count vs max_uses

#### Admin Actions Available
- Activate selected coupons
- Deactivate selected coupons

## Coupon Workflow

### Customer Perspective
```
1. Browse Products → 2. Add to Cart → 3. View Coupons (optional)
    ↓
4. Apply Coupon in Cart → 5. Proceed to Checkout
    ↓
6. Confirm Coupon → 7. Complete Order
    ↓
8. Order placed with discount applied
```

### Coupon Validation Flow
```
When applying/using coupon:
1. Check coupon exists and code matches ✓
2. Check is_active = True ✓
3. Check valid_from ≤ current_time ≤ valid_to ✓
4. Check used_count < max_uses ✓
5. Check order_total ≥ minimum_order ✓
6. Calculate discount (handling % and fixed amounts) ✓
7. Apply to order and increment used_count ✓
```

## Views & URLs

### Frontend URLs
- `/coupons/` - List all active coupons
- `/coupons/apply/` - AJAX endpoint for coupon application
- `/cart/apply-coupon/` - Apply coupon from cart page
- `/cart/remove-coupon/` - Remove coupon from cart

### Template Files
- `templates/coupons/coupon_list.html` - Coupon listing page
- `templates/cart/cart_detail.html` - Updated with coupon section
- `templates/orders/checkout.html` - Enhanced coupon application

## Key Features

✅ **Flexible Discounts**: Support both percentage and fixed amount discounts
✅ **Time-Based**: Set precise validity periods
✅ **Usage Limits**: Control number of uses per coupon
✅ **Minimum Orders**: Require minimum purchase for coupon validity
✅ **Real-time Validation**: Instant feedback when applying coupons
✅ **Admin Dashboard**: Comprehensive coupon management interface
✅ **Order Tracking**: Coupons linked to orders for reporting
✅ **Cart Integration**: Apply and manage coupons before checkout
✅ **AJAX Support**: Smooth user experience without page reloads
✅ **Security**: Case-insensitive coupon code matching, SQL injection prevention

## Testing Checklist

- [ ] Create a test coupon in admin
- [ ] Apply coupon in cart page
- [ ] Remove coupon from cart page
- [ ] Apply coupon at checkout
- [ ] Verify discount calculation (percentage)
- [ ] Verify discount calculation (fixed amount)
- [ ] Test minimum order requirement
- [ ] Test expired coupon (should show error)
- [ ] Test usage limit (should reject after max uses)
- [ ] Verify coupon code case-insensitivity
- [ ] View order with applied coupon
- [ ] Check admin coupon list and status indicators
- [ ] Test invalid coupon code

## API Reference

### Apply Coupon (AJAX)
**Endpoint**: `POST /coupons/apply/`

**Request**:
```
code: "WELCOME10"
```

**Response (Success)**:
```json
{
  "success": true,
  "message": "Coupon \"WELCOME10\" applied successfully!",
  "discount": "100.00",
  "code": "WELCOME10",
  "discount_type": "percent",
  "discount_value": "10.00"
}
```

**Response (Error)**:
```json
{
  "success": false,
  "message": "Invalid coupon code. Please check and try again."
}
```

## Troubleshooting

### Coupon not applying
1. Check if coupon code spelling is correct
2. Verify coupon is active in admin
3. Check if current date is within valid_from and valid_to
4. Confirm order total meets minimum_order requirement
5. Check if usage limit has been reached

### Discount not showing in cart
1. Refresh the page
2. Clear browser cache
3. Verify coupon is valid (use admin to check)
4. Reapply the coupon

### Usage count not updating
1. Verify order was successfully placed
2. Check order status is not "cancelled"
3. Coupon used_count increments only on successful order creation

## Security Notes

- Coupon codes are case-insensitive for better UX
- Used_count is read-only in forms (prevents manipulation)
- Validation happens server-side for security
- Coupons linked to orders for audit trail

## Future Enhancements

- [ ] Coupon categories/tags
- [ ] Customer-specific coupons
- [ ] BOGO (Buy One Get One) deals
- [ ] Volume-based discounts
- [ ] Coupon sharing/referral links
- [ ] Email coupon notifications
- [ ] Coupon analytics dashboard
- [ ] QR code generation for coupons

---

**Last Updated**: February 26, 2024
**Version**: 1.0
