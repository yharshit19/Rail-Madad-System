from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from database import users_collection
from bson import ObjectId

class User(UserMixin):
    def __init__(self, user_id, name, email, password_hash, role='user'):
        self.id = str(user_id)
        self.name = name
        self.email = email
        self.password_hash = password_hash
        self.role = role
    
    @classmethod
    def create(cls, name, email, password, role='user'):
        """Create a new user in the database"""
        password_hash = generate_password_hash(password)
        user_data = {
            'name': name,
            'email': email,
            'password_hash': password_hash,
            'role': role
        }
        
        # Insert user into database
        result = users_collection.insert_one(user_data)
        
        # Return user object
        return cls(
            user_id=result.inserted_id,
            name=name, 
            email=email, 
            password_hash=password_hash,
            role=role
        )
    
    @classmethod
    def get_by_email(cls, email):
        """Get user by email"""
        user_data = users_collection.find_one({'email': email})
        if user_data:
            return cls(
                user_id=user_data['_id'],
                name=user_data['name'],
                email=user_data['email'],
                password_hash=user_data['password_hash'],
                role=user_data.get('role', 'user')
            )
        return None
    
    @classmethod
    def get_by_id(cls, user_id):
        """Get user by ID"""
        try:
            user_data = users_collection.find_one({'_id': ObjectId(user_id)})
            if user_data:
                return cls(
                    user_id=user_data['_id'],
                    name=user_data['name'],
                    email=user_data['email'],
                    password_hash=user_data['password_hash'],
                    role=user_data.get('role', 'user')
                )
        except:
            return None
        return None
    
    def check_password(self, password):
        """Check if password matches"""
        return check_password_hash(self.password_hash, password)
    
    def is_admin(self):
        """Check if user is admin"""
        return self.role == 'admin'
    
    def update_profile(self, name=None):
        """Update user profile"""
        update_data = {}
        if name:
            update_data['name'] = name
            self.name = name
        
        if update_data:
            users_collection.update_one(
                {'_id': ObjectId(self.id)}, 
                {'$set': update_data}
            )
        
        return True
    
    @classmethod
    def get_all_users(cls):
        """Get all users (for admin)"""
        users = []
        for user_data in users_collection.find():
            users.append(cls(
                user_id=user_data['_id'],
                name=user_data['name'],
                email=user_data['email'],
                password_hash=user_data['password_hash'],
                role=user_data.get('role', 'user')
            ))
        return users 