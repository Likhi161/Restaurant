# Testing Guide - Restaurant Management System

## 🧪 Manual Testing Guide

### Setup Before Testing
1. Install dependencies: `pip install -r requirements.txt`
2. Configure database in `config.py`
3. Create database: Run `database.sql`
4. Start application: `python app.py`
5. Access: http://127.0.0.1:5000

---

## 👤 User Module Testing

### Test 1: User Registration
**Objective**: Verify user can register successfully

**Steps**:
1. Go to http://127.0.0.1:5000/auth/register
2. Fill form with:
   - Name: John Doe
   - Email: john@example.com
   - Password: Test@1234
   - Confirm: Test@1234
3. Click "Register"

**Expected Result**:
- ✅ Success message shown
- ✅ Redirected to login page
- ✅ Email registered in database

**Edge Cases to Test**:
- Empty fields → Should show "All fields are required!"
- Invalid email → Should show "Invalid email format!"
- Password < 6 chars → Should show error
- Duplicate email → Should show "Email already registered!"
- Password mismatch → Should show "Passwords do not match!"

---

### Test 2: User Login
**Objective**: Verify user login works correctly

**Steps**:
1. Go to http://127.0.0.1:5000/auth/login
2. Enter email: john@example.com
3. Enter password: Test@1234
4. Click "Login"

**Expected Result**:
- ✅ Success message with user name
- ✅ Redirected to /user/dashboard
- ✅ User name shown in navbar
- ✅ Session created

**Edge Cases**:
- Wrong email → Should show "Invalid email or password!"
- Wrong password → Should show "Invalid email or password!"
- Non-existent user → Should show error

---

### Test 3: View Menu
**Objective**: Verify menu items display correctly

**Steps**:
1. Login as user
2. Click "Menu" in navbar
3. Browse items

**Expected Result**:
- ✅ Menu items grouped by category
- ✅ Item names, prices, descriptions visible
- ✅ Add to cart buttons present
- ✅ Sample data items displayed

---

### Test 4: Add to Cart
**Objective**: Verify items add to cart correctly

**Steps**:
1. On Menu page
2. Select quantity (e.g., 2)
3. Click "Add to Cart"

**Expected Result**:
- ✅ Item added message shown
- ✅ Cart count increases in navbar
- ✅ Redirected back to menu

**Edge Cases**:
- Quantity = 0 → Should default to 1
- Quantity > 10 → Should be capped
- Same item twice → Quantity should increase

---

### Test 5: Manage Cart
**Objective**: Verify cart operations work

**Steps**:
1. Click "Cart" in navbar
2. Update quantities
3. Remove items

**Expected Result**:
- ✅ Cart displays all items
- ✅ Subtotal updates on quantity change
- ✅ Total shows with 10% tax
- ✅ Items removable
- ✅ Can continue shopping

---

### Test 6: Place Order
**Objective**: Verify order placement works

**Steps**:
1. Add items to cart
2. Click "Place Order"
3. Review confirmation

**Expected Result**:
- ✅ Order created in database
- ✅ Order ID returned
- ✅ Cart cleared
- ✅ Redirected to orders page

---

### Test 7: View Order History
**Objective**: Verify order history displays

**Steps**:
1. Click "Orders" in navbar
2. View order list
3. Click on an order

**Expected Result**:
- ✅ All user's orders displayed
- ✅ Order ID, date, total, status shown
- ✅ Orders ordered by date (newest first)
- ✅ Can view order details

---

### Test 8: User Logout
**Objective**: Verify logout works

**Steps**:
1. Click "Logout" button
2. Try to access protected page

**Expected Result**:
- ✅ Session cleared
- ✅ Redirected to home
- ✅ Can't access /user/dashboard
- ✅ Redirected to login

---

## 👨‍💼 Admin Module Testing

### Test 9: Admin Login
**Objective**: Verify admin login works

**Steps**:
1. Go to http://127.0.0.1:5000/auth/admin-login
2. Enter username: admin
3. Enter password: admin123
4. Click "Login"

**Expected Result**:
- ✅ Admin logged in successfully
- ✅ Redirected to /admin/dashboard
- ✅ Admin name shown in navbar
- ✅ Session created as admin

---

### Test 10: Admin Dashboard
**Objective**: Verify dashboard statistics

**Steps**:
1. Login as admin
2. View dashboard

**Expected Result**:
- ✅ Total Orders displayed
- ✅ Pending Orders count
- ✅ Total Menu Items count
- ✅ Total Revenue calculated
- ✅ Quick action links available

---

### Test 11: Add Menu Item
**Objective**: Verify adding menu items

**Steps**:
1. Go to Menu Items
2. Click "Add New Item"
3. Fill form:
   - Name: Test Pizza
   - Description: Delicious test item
   - Price: 9.99
   - Category: Pizza
   - Image: Upload an image
4. Click "Add Item"

**Expected Result**:
- ✅ Item added to database
- ✅ Image uploaded to /uploads
- ✅ Success message shown
- ✅ Item appears in menu list
- ✅ Available for user orders

**Edge Cases**:
- No name → Should show required
- Invalid price → Should show error
- Large image → Should show size limit error
- Wrong file type → Should show format error

---

### Test 12: Edit Menu Item
**Objective**: Verify editing menu items

**Steps**:
1. Go to Menu Items
2. Click "Edit" on an item
3. Modify details
4. Click "Update Item"

**Expected Result**:
- ✅ Changes saved to database
- ✅ Success message shown
- ✅ Item list updated
- ✅ Changes reflected in user menu

---

### Test 13: Delete Menu Item
**Objective**: Verify deleting menu items

**Steps**:
1. Go to Menu Items
2. Click "Delete" on an item
3. Confirm deletion

**Expected Result**:
- ✅ Item removed from database
- ✅ Image deleted from /uploads
- ✅ Success message shown
- ✅ Item no longer in menu
- ✅ Can't order deleted items

---

### Test 14: View Orders
**Objective**: Verify order management

**Steps**:
1. Go to Orders
2. View all orders
3. Filter by status

**Expected Result**:
- ✅ All orders displayed
- ✅ Customer info shown
- ✅ Filter by status works
- ✅ Order details accessible

---

### Test 15: Update Order Status
**Objective**: Verify status updates

**Steps**:
1. View an order detail
2. Change status from "Pending" to "Preparing"
3. Click "Update Status"

**Expected Result**:
- ✅ Status updated in database
- ✅ Success message shown
- ✅ Status reflected in order list
- ✅ Can progress through all statuses

---

## 🔒 Security Testing

### Test 16: Password Hashing
**Objective**: Verify passwords are hashed

**Steps**:
1. Check database directly
2. Look at user password field

**Expected Result**:
- ✅ Passwords are hashed (bcrypt format)
- ✅ Not stored in plain text
- ✅ Different hash each time (same password)

---

### Test 17: SQL Injection Prevention
**Objective**: Verify SQL injection is prevented

**Steps**:
1. Try login with: `admin' OR '1'='1`
2. Try to register with special SQL characters

**Expected Result**:
- ✅ Injection attempt fails
- ✅ No database errors exposed
- ✅ Proper error message shown

---

### Test 18: Session Security
**Objective**: Verify sessions are secure

**Steps**:
1. Login as user
2. Try to access admin routes directly
3. Logout and try to access user pages

**Expected Result**:
- ✅ Can't access admin routes as user
- ✅ Redirected to login page
- ✅ Session cleared after logout
- ✅ Can't access protected pages

---

## 📱 Responsive Design Testing

### Test 19: Mobile View
**Objective**: Verify responsive design

**Steps**:
1. Open in desktop browser
2. Press F12 to open DevTools
3. Toggle device toolbar
4. Test on mobile sizes (320px, 768px)

**Expected Result**:
- ✅ Navigation collapses to menu
- ✅ Cards stack vertically
- ✅ Tables scroll horizontally
- ✅ Buttons remain clickable
- ✅ Forms are usable on mobile

---

## 🎯 Integration Testing

### Test 20: Complete User Journey
**Objective**: Test complete user flow

**Steps**:
1. Register new user
2. Login
3. Browse menu
4. Add items to cart
5. Place order
6. View order status
7. Logout

**Expected Result**:
- ✅ All steps work seamlessly
- ✅ Data persists correctly
- ✅ No unexpected redirects
- ✅ All flash messages appear

---

### Test 21: Complete Admin Journey
**Objective**: Test admin workflow

**Steps**:
1. Login as admin
2. View dashboard
3. Add menu item
4. Edit item
5. View orders
6. Update order status
7. Delete item
8. Logout

**Expected Result**:
- ✅ All operations successful
- ✅ Data updates reflected
- ✅ User sees changes
- ✅ No errors

---

## 🧹 Edge Cases & Error Handling

### Test 22: 404 Error
**Objective**: Verify 404 page

**Steps**:
1. Navigate to non-existent page
2. E.g., /user/invalid-route

**Expected Result**:
- ✅ 404 page displayed
- ✅ Home link available
- ✅ Proper error message

---

### Test 23: Database Connection Error
**Objective**: Verify error handling

**Steps**:
1. Stop MySQL service
2. Try to access application
3. Attempt any database operation

**Expected Result**:
- ✅ Graceful error message
- ✅ No stack traces shown
- ✅ User can navigate away

---

### Test 24: File Upload Errors
**Objective**: Verify upload validation

**Steps**:
1. Try to upload non-image file
2. Try to upload very large file
3. Try empty file

**Expected Result**:
- ✅ Upload rejected
- ✅ Error message shown
- ✅ Form remains usable

---

## ✅ Testing Checklist

- [ ] All registration flows tested
- [ ] All login flows tested
- [ ] Menu display tested
- [ ] Cart operations tested
- [ ] Order placement tested
- [ ] Order history tested
- [ ] Admin menu management tested
- [ ] Admin order management tested
- [ ] Logout tested
- [ ] Password hashing verified
- [ ] Session security tested
- [ ] Mobile responsiveness tested
- [ ] Error pages tested
- [ ] Complete user journey tested
- [ ] Complete admin journey tested
- [ ] Security vulnerabilities checked
- [ ] Database backup tested
- [ ] File upload limits tested
- [ ] Form validation tested
- [ ] Flash messages tested

---

## 🐛 Bug Report Template

If you find issues:

```
**Title**: Brief description of issue

**Environment**:
- OS: [Windows/Linux/Mac]
- Browser: [Chrome/Firefox/Safari]
- Python: [version]
- MySQL: [version]

**Steps to Reproduce**:
1. 
2. 
3. 

**Expected Behavior**:


**Actual Behavior**:


**Screenshots**:


**Logs/Error Messages**:
```

---

## 📊 Performance Testing

### Load Testing
- Test with 100 concurrent users
- Test with 1000+ menu items
- Test with 10000+ orders
- Measure response times

### Database Optimization
- Monitor slow queries
- Analyze query execution
- Check index usage
- Verify connection pooling

---

## 🔄 Regression Testing

Before each release:
- [ ] Run all test cases
- [ ] Check all routes
- [ ] Verify database operations
- [ ] Test file uploads
- [ ] Check responsive design
- [ ] Verify error handling
- [ ] Test security measures

---

## 📚 Automated Testing (Future)

Consider implementing with pytest:

```python
# Example test structure
import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200

def test_user_registration(client):
    response = client.post('/auth/register', data={
        'name': 'Test User',
        'email': 'test@example.com',
        'password': 'test123',
        'confirm_password': 'test123'
    })
    assert response.status_code == 302  # Redirect
```

---

**Last Updated**: February 2026
**Version**: 1.0.0

Good luck with testing! 🚀
