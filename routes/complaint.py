from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from models.complaint import Complaint
import os
from werkzeug.utils import secure_filename
import uuid

complaint_bp = Blueprint('complaint', __name__, url_prefix='/complaint')

# Configure upload folder
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@complaint_bp.route('/new', methods=['GET', 'POST'])
@login_required
def new():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        category = request.form.get('category')
        train_no = request.form.get('train_no')
        pnr_no = request.form.get('pnr_no')
        
        # Validate form data
        if not title or not description or not category:
            flash('Title, description and category are required', 'danger')
            return render_template('complaint/new.html', categories=Complaint.CATEGORIES)
        
        if category not in Complaint.CATEGORIES:
            flash('Invalid category', 'danger')
            return render_template('complaint/new.html', categories=Complaint.CATEGORIES)
        
        # Handle file upload
        image_path = None
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename != '' and allowed_file(file.filename):
                # Create uploads directory if it doesn't exist
                os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                
                # Generate unique filename
                filename = secure_filename(file.filename)
                unique_filename = f"{uuid.uuid4()}_{filename}"
                file_path = os.path.join(UPLOAD_FOLDER, unique_filename)
                
                # Save the file
                file.save(file_path)
                image_path = file_path
        
        # Create new complaint
        try:
            complaint = Complaint.create(
                user_id=current_user.id,
                title=title,
                description=description,
                category=category,
                train_no=train_no,
                pnr_no=pnr_no,
                image_path=image_path
            )
            flash('Complaint submitted successfully', 'success')
            return redirect(url_for('user.dashboard'))
        except Exception as e:
            flash(f'Error submitting complaint: {str(e)}', 'danger')
            return render_template('complaint/new.html', categories=Complaint.CATEGORIES)
    
    return render_template('complaint/new.html', categories=Complaint.CATEGORIES) 