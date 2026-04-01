# 🚆 Rail Madad - Railway Complaint Management System

Rail Madad is a web-based complaint management system for railway services built with Flask and MongoDB. It allows users to register, submit complaints, and track their status, while administrators can manage and resolve these complaints.

## Features

### User Module
- User Registration and Authentication
- Submit new complaints under different categories
- View and track status of submitted complaints
- Update user profile information

### Admin Module
- Admin Dashboard to view all complaints
- Filter complaints by category and status
- Change complaint status (Pending, In Progress, Resolved, Rejected)
- Add comments to provide updates to users
- View registered users

### Complaint Module
- Submit complaints with title, description, and category
- Automatically track submission timestamp
- Status updates with admin comments
- Include train number, PNR number, and photo evidence with complaints

## Technology Stack

- **Backend:** Python with Flask
- **Frontend:** HTML, CSS, Bootstrap 5
- **Database:** MongoDB
- **Authentication:** Flask-Login
- **Password Security:** Werkzeug security features

## Installation and Setup

### Prerequisites
- Python 3.7 or higher
- MongoDB
- Git

### Setup Instructions

1. Clone the repository:
   ```
   git clone https://github.com/your-username/rail-madad.git
   cd rail-madad
   ```

2. Create and activate a virtual environment:
   ```
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Configure MongoDB:
   - Ensure MongoDB is running on your system
   - Create a `.env` file in the root directory with:
   ```
   MONGO_URI=mongodb://localhost:27017/
   DB_NAME=rail_madad
   SECRET_KEY=your-secret-key-here
   ```

5. Run the application:
   ```
   python app.py
   ```

6. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

### Creating an Admin Account

To create the first admin account, navigate to:
```
http://localhost:5000/auth/admin-register
```

Use the admin key: `Admin@123` (This should be changed in production)

## Usage

1. Register as a new user
2. Login with your credentials
3. Submit complaints via the dashboard
4. View and track the status of your complaints
5. Admin users can log in to manage all complaints and update their status

## Project Structure

```
rail_madad/
├── app.py                 # Main application file
├── database.py            # Database connection
├── models/                # Models
│   ├── user.py            # User model
│   └── complaint.py       # Complaint model
├── routes/                # Route blueprints
│   ├── auth.py            # Authentication routes
│   ├── user.py            # User routes
│   ├── admin.py           # Admin routes
│   └── complaint.py       # Complaint routes
├── static/                # Static files
│   ├── css/               # CSS files
│   ├── js/                # JavaScript files
│   └── uploads/           # Uploaded images
├── templates/             # HTML templates
│   ├── auth/              # Authentication templates
│   ├── user/              # User templates
│   ├── admin/             # Admin templates
│   ├── complaint/         # Complaint templates
│   └── base.html          # Base template
└── requirements.txt       # Project dependencies
```

## License

This project is licensed under the MIT License. 