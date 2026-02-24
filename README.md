# Restaurant Management System

A full-stack web application for a Restaurant Management System built with Flask, MySQL, and Bootstrap.

## Features

### User Module
- ✅ User Registration with email validation
- ✅ User Login & Logout (Session Management)
- ✅ View Restaurant Menu with images, price, and description
- ✅ Add items to Cart with quantity selection
- ✅ Update quantity / Remove items from Cart
- ✅ Place Order with automatic total calculation
- ✅ View Order History and status updates
- ✅ View Order Details

### Admin Module
- ✅ Admin Login with secure authentication
- ✅ Dashboard with statistics (total orders, pending orders, items, revenue)
- ✅ Add new food items with image uploads
- ✅ Update food items and pricing
- ✅ Delete food items
- ✅ View all orders with filter options
- ✅ Update order status (Pending, Preparing, Delivered)
- ✅ View order details and customer information

### Technical Features
- ✅ Flask Blueprints for modular code organization
- ✅ MySQL database with proper relationships
- ✅ Password hashing using bcrypt
- ✅ Form validation and error handling
- ✅ Flash messages for user feedback
- ✅ Responsive UI with Bootstrap 5
- ✅ Session management for user authentication
- ✅ File upload for menu item images
- ✅ Clean and commented code

## Project Structure

```
Restaurant/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── database.sql          # Database schema and sample data
├── requirements.txt      # Python dependencies
├── routes/               # Blueprint routes
│   ├── __init__.py
│   ├── auth.py          # Authentication routes
│   ├── user.py          # User routes (menu, cart, orders)
│   └── admin.py         # Admin routes (menu management, orders)
├── templates/           # HTML templates
│   ├── base.html        # Base template with navigation
│   ├── index.html       # Home page
│   ├── about.html       # About page
│   ├── 404.html         # Error pages
│   ├── 500.html
│   ├── auth/            # Authentication templates
│   │   ├── register.html
│   │   ├── login.html
│   │   └── admin_login.html
│   ├── user/            # User templates
│   │   ├── dashboard.html
│   │   ├── menu.html
│   │   ├── cart.html
│   │   ├── orders.html
│   │   └── order_detail.html
│   └── admin/           # Admin templates
│       ├── dashboard.html
│       ├── menu.html
│       ├── add_menu_item.html
│       ├── edit_menu_item.html
│       ├── orders.html
│       └── order_detail.html
├── static/              # Static files
│   ├── style.css        # Custom CSS
│   ├── script.js        # Custom JavaScript
│   └── uploads/         # Uploaded images (created at runtime)
└── README.md           # This file
```

## Database Design

### Tables

#### users
- id (INT, Primary Key)
- name (VARCHAR)
- email (VARCHAR, Unique)
- password (VARCHAR, hashed)
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)

#### admin
- id (INT, Primary Key)
- username (VARCHAR, Unique)
- password (VARCHAR, hashed)
- email (VARCHAR, Unique)
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)

#### menu_items
- id (INT, Primary Key)
- name (VARCHAR)
- description (TEXT)
- price (DECIMAL)
- image (VARCHAR)
- category (VARCHAR)
- is_available (BOOLEAN)
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)

#### orders
- id (INT, Primary Key)
- user_id (INT, Foreign Key)
- total_amount (DECIMAL)
- status (ENUM: Pending, Preparing, Delivered)
- order_date (TIMESTAMP)
- updated_at (TIMESTAMP)

#### order_items
- id (INT, Primary Key)
- order_id (INT, Foreign Key)
- menu_id (INT, Foreign Key)
- quantity (INT)
- subtotal (DECIMAL)
- created_at (TIMESTAMP)

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- MySQL 5.7 or higher
- Git (optional)

### Step 1: Clone/Download the Project
```bash
cd Restaurant
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Setup MySQL Database

#### Option A: Using MySQL Command Line
1. Open MySQL Command Line or MySQL Workbench
2. Create a new connection or use existing
3. Execute the following commands:

```sql
-- Run the database setup script
SOURCE database.sql;
```

Or manually run:
```sql
CREATE DATABASE restaurant_db;
USE restaurant_db;
-- Then run the SQL commands from database.sql
```

#### Option B: Using a GUI Tool
1. Open MySQL Workbench or phpMyAdmin
2. Create new database: `restaurant_db`
3. Import `database.sql` file
4. Or manually execute the SQL commands

### Step 5: Configure Database Connection
Edit `config.py` and update these settings:
```python
DB_HOST = 'localhost'      # Your MySQL host
DB_USER = 'root'           # Your MySQL username
DB_PASSWORD = 'password'   # Your MySQL password
DB_NAME = 'restaurant_db'  # Database name
```

### Step 6: Run the Application
```bash
python app.py
```

The application will start at: `http://127.0.0.1:5000`

## Usage

### User Login/Registration
1. Navigate to `http://127.0.0.1:5000`
2. Click "Register" to create a new account
3. Fill in the registration form with:
   - Full Name
   - Email
   - Password (minimum 6 characters)
4. After registration, use your email and password to login

### User Features
1. **View Menu**: Browse available food items by category
2. **Add to Cart**: Select quantity and add items
3. **Manage Cart**: 
   - Update quantities
   - Remove items
   - View calculated total
4. **Place Order**: Review cart and place order
5. **View Orders**: Check order history and status

### Admin Login
1. Navigate to `http://127.0.0.1:5000/auth/admin-login`
2. Use demo credentials:
   - Username: `admin`
   - Password: `admin123`
3. Or create a new admin in MySQL:
```sql
-- Hash the password using bcrypt first
INSERT INTO admin (username, password, email) 
VALUES ('your_admin', 'hashed_password_here', 'admin@restaurant.com');
```

### Admin Features
1. **Dashboard**: View statistics and quick actions
2. **Menu Management**:
   - View all menu items
   - Add new items with images
   - Edit item details
   - Delete items
3. **Order Management**:
   - View all orders
   - Filter by status
   - View order details
   - Update order status

## Features in Detail

### Form Validation
- Email format validation
- Password strength check (minimum 6 characters)
- Form field validation on both client and server side
- File upload validation (image only, max 16MB)

### Security
- Passwords hashed with bcrypt
- Session-based authentication
- CSRF protection ready
- SQL injection prevention with parameterized queries
- Secure file uploads

### Responsive Design
- Bootstrap 5 framework
- Mobile-friendly interface
- Responsive tables and cards
- Touch-friendly buttons and forms

### User Experience
- Flash messages for feedback
- Loading states for buttons
- Confirmation dialogs for deletions
- Status badges for orders
- Category filtering in menu

## Customization

### Change Secret Key
In `config.py`, change:
```python
SECRET_KEY = 'your-secret-key-change-in-production'
```

### Add More Categories
Edit the category dropdown in `add_menu_item.html`:
```html
<option value="Your Category">Your Category</option>
```

### Modify Styling
Edit `static/style.css` to customize colors and styles.

### Add More Features
- Use Flask extensions like Flask-Mail for email notifications
- Add Flask-SQLAlchemy for ORM (alternative to raw SQL)
- Implement payment gateway integration
- Add order tracking with real-time updates

## Troubleshooting

### MySQL Connection Error
- Ensure MySQL is running
- Check database credentials in `config.py`
- Verify database exists: `SHOW DATABASES;`

### Port Already in Use
Change port in `app.py`:
```python
app.run(debug=config.DEBUG, host='127.0.0.1', port=5001)
```

### File Upload Issues
- Ensure `uploads/` folder has write permissions
- Check file size (max 16MB)
- Verify file extension is allowed (.png, .jpg, .jpeg, .gif)

### Session Issues
- Clear browser cookies
- Check if session folder exists (created automatically)
- Verify `SECRET_KEY` is set in config

## Production Deployment

### Before Deploying
1. Change `DEBUG = False` in `config.py`
2. Use a strong `SECRET_KEY`
3. Use environment variables for sensitive data:
```python
import os
DB_PASSWORD = os.getenv('DB_PASSWORD', 'default_password')
SECRET_KEY = os.getenv('SECRET_KEY', 'fallback-key')
```

4. Use a production WSGI server like Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 app:app
```

5. Use HTTPS (enable `SESSION_COOKIE_SECURE = True`)

## Technologies Used

- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Backend**: Python 3.8+, Flask 2.3.2
- **Database**: MySQL 5.7+
- **Authentication**: bcrypt for password hashing
- **File Handling**: Werkzeug for secure uploads
- **Session Management**: Flask-Session

## Dependencies

See `requirements.txt` for all dependencies:
- Flask: Web framework
- Flask-Session: Server-side session management
- mysql-connector-python: MySQL database connector
- bcrypt: Password hashing
- Werkzeug: Utilities for secure file handling

## License

This project is provided as-is for educational purposes.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review error messages in terminal
3. Check MySQL logs for database issues
4. Ensure all dependencies are installed

## Future Enhancements

- Email notifications for order confirmations
- Payment gateway integration (Stripe, PayPal)
- Real-time order tracking
- Customer reviews and ratings
- Inventory management
- Multiple restaurant support
- Mobile app
- Analytics dashboard
- Email-based password reset
- Two-factor authentication
- Order cancellation and refunds

---

**Created**: February 2026
**Version**: 1.0.0

Enjoy your Restaurant Management System! 🍕🍔🍜
