from database import complaints_collection
from bson import ObjectId
from datetime import datetime

class Complaint:
    CATEGORIES = [
        'Cleanliness', 
        'Staff Behavior', 
        'Train Delay', 
        'Booking Issues',
        'Food Quality',
        'Safety Concerns',
        'Facilities',
        'Other'
    ]
    
    STATUS_TYPES = ['Pending', 'In Progress', 'Resolved', 'Rejected']
    
    def __init__(self, complaint_id, user_id, title, description, category, train_no=None, pnr_no=None, image_path=None, status='Pending', timestamp=None, comments=None):
        self.id = str(complaint_id)
        self.user_id = str(user_id)
        self.title = title
        self.description = description
        self.category = category
        self.train_no = train_no
        self.pnr_no = pnr_no
        self.image_path = image_path
        self.status = status
        self.timestamp = timestamp or datetime.now()
        self.comments = comments or []
    
    @classmethod
    def create(cls, user_id, title, description, category, train_no=None, pnr_no=None, image_path=None):
        """Create a new complaint in the database"""
        if category not in cls.CATEGORIES:
            raise ValueError(f"Category must be one of: {', '.join(cls.CATEGORIES)}")
        
        complaint_data = {
            'user_id': ObjectId(user_id),
            'title': title,
            'description': description,
            'category': category,
            'train_no': train_no,
            'pnr_no': pnr_no,
            'image_path': image_path,
            'status': 'Pending',
            'timestamp': datetime.now(),
            'comments': []
        }
        
        # Insert complaint into database
        result = complaints_collection.insert_one(complaint_data)
        
        # Return complaint object
        return cls(
            complaint_id=result.inserted_id,
            user_id=user_id,
            title=title, 
            description=description, 
            category=category,
            train_no=train_no,
            pnr_no=pnr_no,
            image_path=image_path
        )
    
    @classmethod
    def get_by_id(cls, complaint_id):
        """Get complaint by ID"""
        try:
            complaint_data = complaints_collection.find_one({'_id': ObjectId(complaint_id)})
            if complaint_data:
                return cls(
                    complaint_id=complaint_data['_id'],
                    user_id=complaint_data['user_id'],
                    title=complaint_data['title'],
                    description=complaint_data['description'],
                    category=complaint_data['category'],
                    train_no=complaint_data.get('train_no'),
                    pnr_no=complaint_data.get('pnr_no'),
                    image_path=complaint_data.get('image_path'),
                    status=complaint_data['status'],
                    timestamp=complaint_data['timestamp'],
                    comments=complaint_data.get('comments', [])
                )
        except:
            return None
        return None
    
    @classmethod
    def get_user_complaints(cls, user_id):
        """Get all complaints for a user"""
        complaints = []
        for complaint_data in complaints_collection.find({'user_id': ObjectId(user_id)}):
            complaints.append(cls(
                complaint_id=complaint_data['_id'],
                user_id=complaint_data['user_id'],
                title=complaint_data['title'],
                description=complaint_data['description'],
                category=complaint_data['category'],
                train_no=complaint_data.get('train_no'),
                pnr_no=complaint_data.get('pnr_no'),
                image_path=complaint_data.get('image_path'),
                status=complaint_data['status'],
                timestamp=complaint_data['timestamp'],
                comments=complaint_data.get('comments', [])
            ))
        return complaints
    
    @classmethod
    def get_all_complaints(cls):
        """Get all complaints (for admin)"""
        complaints = []
        for complaint_data in complaints_collection.find().sort('timestamp', -1):
            complaints.append(cls(
                complaint_id=complaint_data['_id'],
                user_id=complaint_data['user_id'],
                title=complaint_data['title'],
                description=complaint_data['description'],
                category=complaint_data['category'],
                train_no=complaint_data.get('train_no'),
                pnr_no=complaint_data.get('pnr_no'),
                image_path=complaint_data.get('image_path'),
                status=complaint_data['status'],
                timestamp=complaint_data['timestamp'],
                comments=complaint_data.get('comments', [])
            ))
        return complaints
    
    @classmethod
    def filter_complaints(cls, category=None, status=None):
        """Filter complaints by category and/or status"""
        query = {}
        if category:
            query['category'] = category
        if status:
            query['status'] = status
        
        complaints = []
        for complaint_data in complaints_collection.find(query).sort('timestamp', -1):
            complaints.append(cls(
                complaint_id=complaint_data['_id'],
                user_id=complaint_data['user_id'],
                title=complaint_data['title'],
                description=complaint_data['description'],
                category=complaint_data['category'],
                train_no=complaint_data.get('train_no'),
                pnr_no=complaint_data.get('pnr_no'),
                image_path=complaint_data.get('image_path'),
                status=complaint_data['status'],
                timestamp=complaint_data['timestamp'],
                comments=complaint_data.get('comments', [])
            ))
        return complaints
    
    def update_status(self, status, comment=None):
        """Update complaint status"""
        if status not in self.STATUS_TYPES:
            raise ValueError(f"Status must be one of: {', '.join(self.STATUS_TYPES)}")
        
        update_data = {'status': status}
        self.status = status
        
        if comment:
            update_data['$push'] = {
                'comments': {
                    'text': comment,
                    'timestamp': datetime.now()
                }
            }
            self.comments.append({
                'text': comment,
                'timestamp': datetime.now()
            })
        
        complaints_collection.update_one(
            {'_id': ObjectId(self.id)}, 
            {'$set': {'status': status}} if not comment else {
                '$set': {'status': status},
                '$push': {
                    'comments': {
                        'text': comment,
                        'timestamp': datetime.now()
                    }
                }
            }
        )
        
        return True 