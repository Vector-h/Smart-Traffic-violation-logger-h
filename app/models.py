from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import uuid

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, index=True, nullable=False)
    email = db.Column(db.String(120), unique=True, index=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

class Violation(db.Model):
    __tablename__ = 'violations'
    
    # Use a string ID (UUID) so it's not easily guessable
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    vehicle_number = db.Column(db.String(20), index=True, nullable=False)
    violation_type = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    fine_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='Unpaid', nullable=False) # 'Unpaid' or 'Paid'
    qr_code_path = db.Column(db.String(200), nullable=True)

    def __repr__(self):
        return f'<Violation {self.vehicle_number} - {self.violation_type}>'
