from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models.complaint import Complaint
from models.user import User
from functools import wraps

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# Admin required decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            flash('Access denied: Admin privileges required', 'danger')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    # Get all complaints with optional filters
    category = request.args.get('category')
    status = request.args.get('status')
    
    if category or status:
        complaints = Complaint.filter_complaints(category=category, status=status)
    else:
        complaints = Complaint.get_all_complaints()
    
    return render_template(
        'admin/dashboard.html', 
        complaints=complaints,
        categories=Complaint.CATEGORIES,
        status_types=Complaint.STATUS_TYPES,
        selected_category=category,
        selected_status=status
    )

@admin_bp.route('/users')
@login_required
@admin_required
def users():
    users = User.get_all_users()
    return render_template('admin/users.html', users=users)

@admin_bp.route('/profile', methods=['GET', 'POST'])
@login_required
@admin_required
def profile():
    if request.method == 'POST':
        name = request.form.get('name')
        
        # Update admin profile
        current_user.update_profile(name=name)
        flash('Profile updated successfully', 'success')
        return redirect(url_for('admin.profile'))
    
    return render_template('admin/profile.html')

@admin_bp.route('/view-complaint/<complaint_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def view_complaint(complaint_id):
    complaint = Complaint.get_by_id(complaint_id)
    
    if not complaint:
        flash('Complaint not found', 'danger')
        return redirect(url_for('admin.dashboard'))
    
    if request.method == 'POST':
        status = request.form.get('status')
        comment = request.form.get('comment')
        
        if status not in Complaint.STATUS_TYPES:
            flash('Invalid status', 'danger')
            return redirect(url_for('admin.view_complaint', complaint_id=complaint_id))
        
        # Update complaint status
        complaint.update_status(status, comment)
        flash('Complaint status updated', 'success')
        return redirect(url_for('admin.view_complaint', complaint_id=complaint_id))
    
    return render_template('admin/view_complaint.html', complaint=complaint, status_types=Complaint.STATUS_TYPES) 