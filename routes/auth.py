from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, current_user, login_required
from models.user import User

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('user.dashboard'))
    
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validate form data
        if not name or not email or not password:
            flash('All fields are required', 'danger')
            return render_template('auth/register.html')
        
        if password != confirm_password:
            flash('Passwords do not match', 'danger')
            return render_template('auth/register.html')
        
        # Check if user already exists
        existing_user = User.get_by_email(email)
        if existing_user:
            flash('Email already registered', 'danger')
            return render_template('auth/register.html')
        
        # Create new user
        user = User.create(name, email, password)
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        if current_user.is_admin():
            return redirect(url_for('admin.dashboard'))
        return redirect(url_for('user.dashboard'))
    
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Validate form data
        if not email or not password:
            flash('Email and password are required', 'danger')
            return render_template('auth/login.html')
        
        # Get user by email
        user = User.get_by_email(email)
        if not user or not user.check_password(password):
            flash('Invalid email or password', 'danger')
            return render_template('auth/login.html')
        
        # Log in user
        login_user(user)
        flash('Login successful!', 'success')
        
        # Redirect based on role
        if user.is_admin():
            return redirect(url_for('admin.dashboard'))
        return redirect(url_for('user.dashboard'))
    
    return render_template('auth/login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out', 'info')
    return redirect(url_for('auth.login'))

@auth_bp.route('/admin-register', methods=['GET', 'POST'])
def admin_register():
    # This is a special route for creating the first admin
    # In production, you'd want to secure this better
    
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        admin_key = request.form.get('admin_key')
        
        # Very simple admin key check - in production, use a more secure approach
        if admin_key != 'Admin@123':
            flash('Invalid admin key', 'danger')
            return render_template('auth/admin_register.html')
        
        # Validate form data
        if not name or not email or not password:
            flash('All fields are required', 'danger')
            return render_template('auth/admin_register.html')
        
        # Check if user already exists
        existing_user = User.get_by_email(email)
        if existing_user:
            flash('Email already registered', 'danger')
            return render_template('auth/admin_register.html')
        
        # Create new admin user
        user = User.create(name, email, password, role='admin')
        flash('Admin registration successful! Please log in.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/admin_register.html') 