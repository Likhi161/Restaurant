"""
Admin Routes - Menu Management and Order Management
"""
from flask import Blueprint, render_template, request, session, redirect, url_for, flash, jsonify, send_from_directory
import mysql.connector
from mysql.connector import Error
from functools import wraps
from werkzeug.utils import secure_filename
import os
import config

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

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

def admin_login_required(f):
    """Decorator to check if admin is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session:
            flash('Please login as admin!', 'warning')
            return redirect(url_for('auth.admin_login'))
        return f(*args, **kwargs)
    return decorated_function

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in config.ALLOWED_EXTENSIONS

# ======================== ADMIN DASHBOARD ========================

@admin_bp.route('/dashboard')
@admin_login_required
def dashboard():
    """Admin dashboard with statistics"""
    conn = get_db_connection()
    stats = {}
    
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            
            # Total orders
            cursor.execute("SELECT COUNT(*) as count FROM orders")
            stats['total_orders'] = cursor.fetchone()['count']
            
            # Pending orders
            cursor.execute("SELECT COUNT(*) as count FROM orders WHERE status = 'Pending'")
            stats['pending_orders'] = cursor.fetchone()['count']
            
            # Total menu items
            cursor.execute("SELECT COUNT(*) as count FROM menu_items")
            stats['total_items'] = cursor.fetchone()['count']
            
            # Total revenue
            cursor.execute("SELECT COALESCE(SUM(total_amount), 0) as total FROM orders WHERE status = 'Delivered'")
            stats['total_revenue'] = cursor.fetchone()['total']
            
            cursor.close()
            conn.close()
        except Error as e:
            flash(f'Error: {str(e)}', 'danger')
            conn.close()
    
    return render_template('admin/dashboard.html', stats=stats)

# ======================== MANAGE MENU ITEMS ========================

@admin_bp.route('/menu')
@admin_login_required
def manage_menu():
    """View all menu items"""
    conn = get_db_connection()
    menu_items = []
    
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT id, name, description, price, image, category, is_available, created_at 
                FROM menu_items 
                ORDER BY category, name
            """
            cursor.execute(query)
            menu_items = cursor.fetchall()
            cursor.close()
            conn.close()
        except Error as e:
            flash(f'Error: {str(e)}', 'danger')
            conn.close()
    
    return render_template('admin/menu.html', menu_items=menu_items)

# ======================== ADD MENU ITEM ========================

@admin_bp.route('/menu/add', methods=['GET', 'POST'])
@admin_login_required
def add_menu_item():
    """Add new menu item"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        description = request.form.get('description', '').strip()
        price = request.form.get('price', '')
        category = request.form.get('category', '').strip()
        image_file = request.files.get('image')
        
        # Validation
        if not name or not price or not category:
            flash('Name, price, and category are required!', 'danger')
            return redirect(url_for('admin.add_menu_item'))
        
        try:
            price = float(price)
            if price < 0:
                raise ValueError("Price cannot be negative")
        except ValueError:
            flash('Invalid price format!', 'danger')
            return redirect(url_for('admin.add_menu_item'))
        
        image_filename = None
        if image_file and image_file.filename and allowed_file(image_file.filename):
            try:
                filename = secure_filename(image_file.filename)
                filename = f"{int(__import__('time').time())}_{filename}"
                image_file.save(os.path.join(config.UPLOAD_FOLDER, filename))
                image_filename = filename
            except Exception as e:
                flash(f'Error uploading image: {str(e)}', 'danger')
        
        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()
                query = """
                    INSERT INTO menu_items (name, description, price, image, category, is_available)
                    VALUES (%s, %s, %s, %s, %s, TRUE)
                """
                cursor.execute(query, (name, description, price, image_filename, category))
                conn.commit()
                cursor.close()
                conn.close()
                
                flash('Menu item added successfully!', 'success')
                return redirect(url_for('admin.manage_menu'))
            except Error as e:
                flash(f'Error: {str(e)}', 'danger')
                conn.close()
        else:
            flash('Database connection failed!', 'danger')
        
        return redirect(url_for('admin.add_menu_item'))
    
    return render_template('admin/add_menu_item.html')

# ======================== EDIT MENU ITEM ========================

@admin_bp.route('/menu/edit/<int:menu_id>', methods=['GET', 'POST'])
@admin_login_required
def edit_menu_item(menu_id):
    """Edit menu item"""
    conn = get_db_connection()
    menu_item = None
    
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            query = "SELECT * FROM menu_items WHERE id = %s"
            cursor.execute(query, (menu_id,))
            menu_item = cursor.fetchone()
            cursor.close()
            
            if not menu_item:
                flash('Menu item not found!', 'danger')
                conn.close()
                return redirect(url_for('admin.manage_menu'))
            
            if request.method == 'POST':
                name = request.form.get('name', '').strip()
                description = request.form.get('description', '').strip()
                price = request.form.get('price', '')
                category = request.form.get('category', '').strip()
                is_available = request.form.get('is_available') == 'on'
                image_file = request.files.get('image')
                
                # Validation
                if not name or not price or not category:
                    flash('Name, price, and category are required!', 'danger')
                    conn.close()
                    return redirect(url_for('admin.edit_menu_item', menu_id=menu_id))
                
                try:
                    price = float(price)
                    if price < 0:
                        raise ValueError("Price cannot be negative")
                except ValueError:
                    flash('Invalid price format!', 'danger')
                    conn.close()
                    return redirect(url_for('admin.edit_menu_item', menu_id=menu_id))
                
                image_filename = menu_item['image']
                
                # Handle new image upload
                if image_file and image_file.filename and allowed_file(image_file.filename):
                    try:
                        # Delete old image if exists
                        if image_filename:
                            old_path = os.path.join(config.UPLOAD_FOLDER, image_filename)
                            if os.path.exists(old_path):
                                os.remove(old_path)
                        
                        filename = secure_filename(image_file.filename)
                        filename = f"{int(__import__('time').time())}_{filename}"
                        image_file.save(os.path.join(config.UPLOAD_FOLDER, filename))
                        image_filename = filename
                    except Exception as e:
                        flash(f'Error uploading image: {str(e)}', 'danger')
                
                cursor = conn.cursor()
                update_query = """
                    UPDATE menu_items 
                    SET name = %s, description = %s, price = %s, image = %s, 
                        category = %s, is_available = %s
                    WHERE id = %s
                """
                cursor.execute(update_query, (name, description, price, image_filename, category, is_available, menu_id))
                conn.commit()
                cursor.close()
                
                flash('Menu item updated successfully!', 'success')
                conn.close()
                return redirect(url_for('admin.manage_menu'))
            
            conn.close()
        except Error as e:
            flash(f'Error: {str(e)}', 'danger')
            conn.close()
    else:
        flash('Database connection failed!', 'danger')
        return redirect(url_for('admin.manage_menu'))
    
    return render_template('admin/edit_menu_item.html', menu_item=menu_item)

# ======================== DELETE MENU ITEM ========================

@admin_bp.route('/menu/delete/<int:menu_id>', methods=['POST'])
@admin_login_required
def delete_menu_item(menu_id):
    """Delete menu item"""
    conn = get_db_connection()
    
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            
            # Get image filename before deleting
            query = "SELECT image FROM menu_items WHERE id = %s"
            cursor.execute(query, (menu_id,))
            item = cursor.fetchone()
            
            if item and item['image']:
                image_path = os.path.join(config.UPLOAD_FOLDER, item['image'])
                if os.path.exists(image_path):
                    try:
                        os.remove(image_path)
                    except Exception as e:
                        print(f"Error deleting image: {e}")
            
            # Delete menu item
            delete_query = "DELETE FROM menu_items WHERE id = %s"
            cursor.execute(delete_query, (menu_id,))
            conn.commit()
            cursor.close()
            conn.close()
            
            flash('Menu item deleted successfully!', 'success')
        except Error as e:
            flash(f'Error: {str(e)}', 'danger')
            conn.close()
    else:
        flash('Database connection failed!', 'danger')
    
    return redirect(url_for('admin.manage_menu'))

# ======================== MANAGE ORDERS ========================

@admin_bp.route('/orders')
@admin_login_required
def manage_orders():
    """View all orders"""
    status_filter = request.args.get('status', '')
    
    conn = get_db_connection()
    orders = []
    
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            
            if status_filter:
                query = """
                    SELECT o.id, o.total_amount, o.status, o.order_date, u.name, u.email
                    FROM orders o
                    JOIN users u ON o.user_id = u.id
                    WHERE o.status = %s
                    ORDER BY o.order_date DESC
                """
                cursor.execute(query, (status_filter,))
            else:
                query = """
                    SELECT o.id, o.total_amount, o.status, o.order_date, u.name, u.email
                    FROM orders o
                    JOIN users u ON o.user_id = u.id
                    ORDER BY o.order_date DESC
                """
                cursor.execute(query)
            
            orders = cursor.fetchall()
            cursor.close()
            conn.close()
        except Error as e:
            flash(f'Error: {str(e)}', 'danger')
            conn.close()
    
    return render_template('admin/orders.html', orders=orders, status_filter=status_filter)

# ======================== VIEW ORDER DETAIL ========================

@admin_bp.route('/order/<int:order_id>')
@admin_login_required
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
                SELECT o.id, o.total_amount, o.status, o.order_date, u.name, u.email, u.id as user_id
                FROM orders o
                JOIN users u ON o.user_id = u.id
                WHERE o.id = %s
            """
            cursor.execute(order_query, (order_id,))
            order = cursor.fetchone()
            
            if not order:
                flash('Order not found!', 'danger')
                cursor.close()
                conn.close()
                return redirect(url_for('admin.manage_orders'))
            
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
    
    return render_template('admin/order_detail.html', order=order, order_items=order_items)

# ======================== UPDATE ORDER STATUS ========================

@admin_bp.route('/order/<int:order_id>/status', methods=['POST'])
@admin_login_required
def update_order_status(order_id):
    """Update order status"""
    status = request.form.get('status', '')
    
    if status not in ['Pending', 'Preparing', 'Delivered']:
        flash('Invalid status!', 'danger')
        return redirect(url_for('admin.view_order_detail', order_id=order_id))
    
    conn = get_db_connection()
    
    if conn:
        try:
            cursor = conn.cursor()
            query = "UPDATE orders SET status = %s WHERE id = %s"
            cursor.execute(query, (status, order_id))
            conn.commit()
            cursor.close()
            conn.close()
            
            flash(f'Order status updated to {status}!', 'success')
        except Error as e:
            flash(f'Error: {str(e)}', 'danger')
            conn.close()
    else:
        flash('Database connection failed!', 'danger')
    
    return redirect(url_for('admin.view_order_detail', order_id=order_id))
