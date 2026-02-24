"""
User Routes - Menu, Cart, Orders, and Order History
"""
from flask import Blueprint, render_template, request, session, redirect, url_for, flash, jsonify
import mysql.connector
from mysql.connector import Error
from functools import wraps
from datetime import datetime
import config

user_bp = Blueprint('user', __name__, url_prefix='/user')

def get_db_connection():
    """Create database connection"""
    try:
        conn = mysql.connector.connect(
            host=config.DB_HOST,
            user=config.DB_USER,
            password=config.DB_PASSWORD,
            database=config.DB_NAME
        )
        return conn
    except Error as e:
        print(f"Error: {e}")
        return None

def login_required(f):
    """Decorator to check if user is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to continue!', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def get_cart():
    """Get cart from session"""
    if 'cart' not in session:
        session['cart'] = {}
    return session['cart']

def save_cart(cart):
    """Save cart to session"""
    session['cart'] = cart
    session.modified = True

# ======================== USER DASHBOARD ========================

@user_bp.route('/dashboard')
@login_required
def dashboard():
    """User dashboard route"""
    user_name = session.get('user_name')
    return render_template('user/dashboard.html', user_name=user_name)

# ======================== VIEW MENU ========================

@user_bp.route('/menu')
@login_required
def menu():
    """View menu items route"""
    conn = get_db_connection()
    menu_items = []
    
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT id, name, description, price, image, category, is_available 
                FROM menu_items 
                WHERE is_available = TRUE
                ORDER BY category, name
            """
            cursor.execute(query)
            menu_items = cursor.fetchall()
            cursor.close()
            conn.close()
        except Error as e:
            flash(f'Error: {str(e)}', 'danger')
            conn.close()
    
    cart = get_cart()
    cart_count = sum(cart.values()) if cart else 0
    
    return render_template('user/menu.html', menu_items=menu_items, cart_count=cart_count)

# ======================== ADD TO CART ========================

@user_bp.route('/add-to-cart/<int:menu_id>', methods=['POST'])
@login_required
def add_to_cart(menu_id):
    """Add item to cart"""
    quantity = request.form.get('quantity', '1')
    
    try:
        quantity = int(quantity)
        if quantity < 1:
            quantity = 1
    except ValueError:
        quantity = 1
    
    cart = get_cart()
    
    if menu_id in cart:
        cart[menu_id] += quantity
    else:
        cart[menu_id] = quantity
    
    save_cart(cart)
    flash('Item added to cart!', 'success')
    return redirect(url_for('user.menu'))

# ======================== VIEW CART ========================

@user_bp.route('/cart')
@login_required
def view_cart():
    """View shopping cart"""
    cart = get_cart()
    cart_items = []
    total_amount = 0
    
    if cart:
        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor(dictionary=True)
                placeholders = ','.join(['%s'] * len(cart))
                query = f"""
                    SELECT id, name, price, description 
                    FROM menu_items 
                    WHERE id IN ({placeholders})
                """
                cursor.execute(query, list(cart.keys()))
                menu_items = cursor.fetchall()
                cursor.close()
                conn.close()
                
                for item in menu_items:
                    quantity = cart[item['id']]
                    subtotal = item['price'] * quantity
                    cart_items.append({
                        'id': item['id'],
                        'name': item['name'],
                        'price': item['price'],
                        'quantity': quantity,
                        'subtotal': subtotal
                    })
                    total_amount += subtotal
            except Error as e:
                flash(f'Error: {str(e)}', 'danger')
                conn.close()
    
    return render_template('user/cart.html', 
                         cart_items=cart_items, 
                         total_amount=total_amount)

# ======================== UPDATE CART QUANTITY ========================

@user_bp.route('/update-cart/<int:menu_id>', methods=['POST'])
@login_required
def update_cart(menu_id):
    """Update item quantity in cart"""
    quantity = request.form.get('quantity', '1')
    
    try:
        quantity = int(quantity)
    except ValueError:
        quantity = 1
    
    cart = get_cart()
    
    if quantity <= 0:
        # Remove item if quantity is 0 or less
        if menu_id in cart:
            del cart[menu_id]
            flash('Item removed from cart!', 'success')
    else:
        cart[menu_id] = quantity
        flash('Cart updated!', 'success')
    
    save_cart(cart)
    return redirect(url_for('user.view_cart'))

# ======================== REMOVE FROM CART ========================

@user_bp.route('/remove-from-cart/<int:menu_id>', methods=['POST'])
@login_required
def remove_from_cart(menu_id):
    """Remove item from cart"""
    cart = get_cart()
    
    if menu_id in cart:
        del cart[menu_id]
        flash('Item removed from cart!', 'success')
    
    save_cart(cart)
    return redirect(url_for('user.view_cart'))

# ======================== PLACE ORDER ========================

@user_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    """Place order"""
    cart = get_cart()
    
    if not cart:
        flash('Your cart is empty!', 'warning')
        return redirect(url_for('user.menu'))
    
    if request.method == 'POST':
        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor(dictionary=True)
                
                # Calculate total amount
                placeholders = ','.join(['%s'] * len(cart))
                query = f"SELECT id, price FROM menu_items WHERE id IN ({placeholders})"
                cursor.execute(query, list(cart.keys()))
                menu_items = cursor.fetchall()
                
                total_amount = 0
                for item in menu_items:
                    total_amount += item['price'] * cart[item['id']]
                
                # Insert order
                order_query = """
                    INSERT INTO orders (user_id, total_amount, status, order_date) 
                    VALUES (%s, %s, 'Pending', NOW())
                """
                cursor.execute(order_query, (session['user_id'], total_amount))
                order_id = cursor.lastrowid
                
                # Insert order items
                order_item_query = """
                    INSERT INTO order_items (order_id, menu_id, quantity, subtotal) 
                    VALUES (%s, %s, %s, %s)
                """
                
                for menu_id, quantity in cart.items():
                    # Get item price
                    price_query = "SELECT price FROM menu_items WHERE id = %s"
                    cursor.execute(price_query, (menu_id,))
                    item = cursor.fetchone()
                    subtotal = item['price'] * quantity
                    cursor.execute(order_item_query, (order_id, menu_id, quantity, subtotal))
                
                conn.commit()
                cursor.close()
                conn.close()
                
                # Clear cart
                session['cart'] = {}
                session.modified = True
                
                flash(f'Order placed successfully! Order ID: {order_id}', 'success')
                return redirect(url_for('user.view_orders'))
                
            except Error as e:
                conn.rollback()
                flash(f'Error placing order: {str(e)}', 'danger')
                cursor.close()
                conn.close()
    
    return redirect(url_for('user.view_cart'))

# ======================== VIEW ORDERS ========================

@user_bp.route('/orders')
@login_required
def view_orders():
    """View order history"""
    conn = get_db_connection()
    orders = []
    
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT id, total_amount, status, order_date 
                FROM orders 
                WHERE user_id = %s 
                ORDER BY order_date DESC
            """
            cursor.execute(query, (session['user_id'],))
            orders = cursor.fetchall()
            cursor.close()
            conn.close()
        except Error as e:
            flash(f'Error: {str(e)}', 'danger')
            conn.close()
    
    return render_template('user/orders.html', orders=orders)

# ======================== VIEW ORDER DETAILS ========================

@user_bp.route('/order/<int:order_id>')
@login_required
def view_order_detail(order_id):
    """View order details"""
    conn = get_db_connection()
    order = None
    order_items = []
    
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            
            # Get order details
            order_query = """
                SELECT id, total_amount, status, order_date 
                FROM orders 
                WHERE id = %s AND user_id = %s
            """
            cursor.execute(order_query, (order_id, session['user_id']))
            order = cursor.fetchone()
            
            if not order:
                flash('Order not found!', 'danger')
                cursor.close()
                conn.close()
                return redirect(url_for('user.view_orders'))
            
            # Get order items
            items_query = """
                SELECT oi.quantity, oi.subtotal, m.name, m.price 
                FROM order_items oi 
                JOIN menu_items m ON oi.menu_id = m.id 
                WHERE oi.order_id = %s
            """
            cursor.execute(items_query, (order_id,))
            order_items = cursor.fetchall()
            
            cursor.close()
            conn.close()
        except Error as e:
            flash(f'Error: {str(e)}', 'danger')
            conn.close()
    
    return render_template('user/order_detail.html', order=order, order_items=order_items)
