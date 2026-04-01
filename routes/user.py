from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models.complaint import Complaint

user_bp = Blueprint('user', __name__, url_prefix='/user')

@user_bp.route('/dashboard')
@login_required
def dashboard():
    if current_user.is_admin():
        return redirect(url_for('admin.dashboard'))
    
    complaints = Complaint.get_user_complaints(current_user.id)
    return render_template('user/dashboard.html', complaints=complaints)

@user_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if current_user.is_admin():
        return redirect(url_for('admin.profile'))
    
    if request.method == 'POST':
        name = request.form.get('name')
        
        # Update user profile
        current_user.update_profile(name=name)
        flash('Profile updated successfully', 'success')
        return redirect(url_for('user.profile'))
    
    return render_template('user/profile.html')

@user_bp.route('/view-complaint/<complaint_id>')
@login_required
def view_complaint(complaint_id):
    complaint = Complaint.get_by_id(complaint_id)
    
    if not complaint or complaint.user_id != current_user.id:
        flash('Complaint not found', 'danger')
        return redirect(url_for('user.dashboard'))
    
    return render_template('user/view_complaint.html', complaint=complaint) 