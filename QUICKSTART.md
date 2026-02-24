# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup Database
Open MySQL and run:
```bash
mysql -u root -p < database.sql
```

Or manually:
1. Create database: `CREATE DATABASE restaurant_db;`
2. Run SQL commands from `database.sql`

### 3. Configure Database
Edit `config.py` with your MySQL credentials:
```python
DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = 'your_password'
DB_NAME = 'restaurant_db'
```

### 4. Run Application
```bash
python app.py
```

### 5. Access Application
- **Home**: http://127.0.0.1:5000
- **User Login**: http://127.0.0.1:5000/auth/login
- **User Register**: http://127.0.0.1:5000/auth/register
- **Admin Login**: http://127.0.0.1:5000/auth/admin-login

## 📝 Demo Credentials

### Admin
- Username: `admin`
- Password: `admin123`

### Sample User (Create your own)
- Register at `/auth/register`
- Use any email and password (min 6 chars)

## 🎯 Quick Features

### For Users
1. Register/Login
2. Browse Menu → Add to Cart → Checkout
3. View Order History

### For Admin
1. Login with admin credentials
2. Manage Menu (Add/Edit/Delete items)
3. Manage Orders (Update status)
4. View Statistics

## 📁 Key Files

| File | Purpose |
|------|---------|
| `app.py` | Main application |
| `config.py` | Configuration |
| `database.sql` | Database schema |
| `routes/` | Application routes |
| `templates/` | HTML files |
| `static/` | CSS, JS, uploads |

## ⚙️ Customization

### Change Port
In `app.py`:
```python
app.run(debug=config.DEBUG, host='127.0.0.1', port=5001)
```

### Add Categories
Edit `templates/admin/add_menu_item.html` - add option to category select

### Modify Styles
Edit `static/style.css`

## 🔧 Troubleshooting

**MySQL error?**
- Ensure MySQL is running
- Check credentials in `config.py`

**Port in use?**
- Change port in `app.py`

**File upload issue?**
- Check `uploads/` folder exists
- Verify file is PNG/JPG/GIF (max 16MB)

## 📚 Full Documentation
See `README.md` for complete documentation

---

**Enjoy your Restaurant Management System!** 🍕
