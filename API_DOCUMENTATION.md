# Restaurant Management System - API Routes Documentation

## Base URL
`http://127.0.0.1:5000`

## Authentication Routes (`/auth`)

### User Registration
- **Route**: `/auth/register`
- **Methods**: GET, POST
- **Description**: Register new user account
- **Parameters**: name, email, password, confirm_password
- **Response**: Redirects to login on success

### User Login
- **Route**: `/auth/login`
- **Methods**: GET, POST
- **Description**: Login user with email and password
- **Parameters**: email, password
- **Response**: Redirects to user dashboard on success

### Admin Login
- **Route**: `/auth/admin-login`
- **Methods**: GET, POST
- **Description**: Login admin account
- **Parameters**: username, password
- **Response**: Redirects to admin dashboard on success
- **Demo Credentials**: username=admin, password=admin123

### Logout
- **Route**: `/auth/logout`
- **Methods**: GET
- **Description**: Logout user/admin and clear session
- **Response**: Redirects to home page

---

## User Routes (`/user`)

### Dashboard
- **Route**: `/user/dashboard`
- **Methods**: GET
- **Auth Required**: Yes (User)
- **Description**: User homepage with quick links

### View Menu
- **Route**: `/user/menu`
- **Methods**: GET
- **Auth Required**: Yes (User)
- **Description**: View all available menu items
- **Query Parameters**: None
- **Features**: Category grouping, images, prices

### Add to Cart
- **Route**: `/user/add-to-cart/<menu_id>`
- **Methods**: POST
- **Auth Required**: Yes (User)
- **Description**: Add menu item to cart
- **Parameters**: quantity (default: 1)
- **Response**: Redirects to menu page

### View Cart
- **Route**: `/user/cart`
- **Methods**: GET
- **Auth Required**: Yes (User)
- **Description**: View shopping cart with all items
- **Features**: Item details, quantity, subtotal, total calculation

### Update Cart
- **Route**: `/user/update-cart/<menu_id>`
- **Methods**: POST
- **Auth Required**: Yes (User)
- **Description**: Update item quantity in cart
- **Parameters**: quantity
- **Response**: Redirects to cart page

### Remove from Cart
- **Route**: `/user/remove-from-cart/<menu_id>`
- **Methods**: POST
- **Auth Required**: Yes (User)
- **Description**: Remove item from cart
- **Response**: Redirects to cart page

### Checkout / Place Order
- **Route**: `/user/checkout`
- **Methods**: GET, POST
- **Auth Required**: Yes (User)
- **Description**: Process order from cart items
- **Response**: Redirects to orders page on success

### View Orders
- **Route**: `/user/orders`
- **Methods**: GET
- **Auth Required**: Yes (User)
- **Description**: View all user's orders with status
- **Features**: Order ID, date, total amount, status

### View Order Details
- **Route**: `/user/order/<order_id>`
- **Methods**: GET
- **Auth Required**: Yes (User)
- **Description**: View detailed information of specific order
- **Features**: Items list, pricing breakdown, order status

---

## Admin Routes (`/admin`)

### Dashboard
- **Route**: `/admin/dashboard`
- **Methods**: GET
- **Auth Required**: Yes (Admin)
- **Description**: Admin homepage with statistics
- **Stats Shown**:
  - Total Orders
  - Pending Orders
  - Total Menu Items
  - Total Revenue

### Manage Menu
- **Route**: `/admin/menu`
- **Methods**: GET
- **Auth Required**: Yes (Admin)
- **Description**: View all menu items
- **Features**: Category, price, image, availability

### Add Menu Item
- **Route**: `/admin/menu/add`
- **Methods**: GET, POST
- **Auth Required**: Yes (Admin)
- **Description**: Add new food item to menu
- **Parameters**: 
  - name (required)
  - description
  - price (required)
  - category (required)
  - image (optional, file)
- **File Types**: PNG, JPG, JPEG, GIF
- **Max File Size**: 16MB

### Edit Menu Item
- **Route**: `/admin/menu/edit/<menu_id>`
- **Methods**: GET, POST
- **Auth Required**: Yes (Admin)
- **Description**: Update menu item details
- **Parameters**: Same as add menu item + is_available

### Delete Menu Item
- **Route**: `/admin/menu/delete/<menu_id>`
- **Methods**: POST
- **Auth Required**: Yes (Admin)
- **Description**: Remove menu item from database

### Manage Orders
- **Route**: `/admin/orders`
- **Methods**: GET
- **Auth Required**: Yes (Admin)
- **Description**: View all orders with filter options
- **Query Parameters**: status (Pending, Preparing, Delivered)
- **Features**: Customer info, order date, amount, status

### View Order Details
- **Route**: `/admin/order/<order_id>`
- **Methods**: GET
- **Auth Required**: Yes (Admin)
- **Description**: View order with items and customer info

### Update Order Status
- **Route**: `/admin/order/<order_id>/status`
- **Methods**: POST
- **Auth Required**: Yes (Admin)
- **Description**: Update order status
- **Parameters**: status (Pending, Preparing, Delivered)

---

## Public Routes

### Home Page
- **Route**: `/`
- **Methods**: GET
- **Auth Required**: No
- **Description**: Homepage with features and login/register buttons

### About Page
- **Route**: `/about`
- **Methods**: GET
- **Auth Required**: No
- **Description**: Information about restaurant

### Error Pages
- **404**: `/static/404.html` - Page not found
- **500**: `/static/500.html` - Server error

---

## Database Entities

### Users Table
```
id (PK)
name
email (UNIQUE)
password (hashed with bcrypt)
created_at
updated_at
```

### Admin Table
```
id (PK)
username (UNIQUE)
password (hashed with bcrypt)
email (UNIQUE)
created_at
updated_at
```

### Menu Items Table
```
id (PK)
name
description
price (DECIMAL)
image
category
is_available (BOOLEAN)
created_at
updated_at
```

### Orders Table
```
id (PK)
user_id (FK → users.id)
total_amount (DECIMAL)
status (ENUM: Pending, Preparing, Delivered)
order_date (TIMESTAMP)
updated_at (TIMESTAMP)
```

### Order Items Table
```
id (PK)
order_id (FK → orders.id)
menu_id (FK → menu_items.id)
quantity (INT)
subtotal (DECIMAL)
created_at (TIMESTAMP)
```

---

## Response Status Codes

- **200 OK**: Request successful
- **302 Found**: Redirect (successful action)
- **400 Bad Request**: Invalid input
- **401 Unauthorized**: Authentication required
- **404 Not Found**: Resource not found
- **500 Internal Server Error**: Server error

---

## Security Features

- Password hashing with bcrypt (12 rounds)
- Session-based authentication
- CSRF protection ready
- SQL injection prevention (parameterized queries)
- Secure file uploads with validation
- Email format validation
- Session timeout management

---

## Sample Request/Response

### Register User
```
POST /auth/register
Content-Type: application/x-www-form-urlencoded

name=John Doe
email=john@example.com
password=secure123
confirm_password=secure123
```

### Add to Cart
```
POST /user/add-to-cart/1
Content-Type: application/x-www-form-urlencoded

quantity=2
```

### Place Order
```
POST /user/checkout
```

---

## Session Variables

### User Session
```python
session['user_id']
session['user_name']
session['user_email']
session['cart']  # Dictionary {menu_id: quantity}
```

### Admin Session
```python
session['admin_id']
session['admin_name']
session['admin_email']
```

---

## Error Messages

Common error messages returned via flash:
- "All fields are required!"
- "Invalid email format!"
- "Password must be at least 6 characters!"
- "Passwords do not match!"
- "Email already registered!"
- "Invalid email or password!"
- "Database connection failed!"
- "Order not found!"
- "Menu item not found!"

---

For more information, see README.md and QUICKSTART.md
