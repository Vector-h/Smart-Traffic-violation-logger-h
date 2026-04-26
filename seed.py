from app import create_app, db
from app.models import User
from config import config

app = create_app('default')

def seed_data():
    with app.app_context():
        # Check if admin user exists
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(username='admin')
            db.session.add(admin)
        
        admin.email = 'vetri@smartlogger.com'
        admin.set_password('vetri1234')
        db.session.commit()
        print("Admin user updated successfully.")
        print("Email: vetri@smartlogger.com")
        print("Password: vetri1234")

if __name__ == '__main__':
    seed_data()
