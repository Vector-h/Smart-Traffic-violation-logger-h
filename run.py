import os
from app import create_app, db
from app.models import User, Violation

# Create app instance using default config
app = create_app(os.getenv('FLASK_CONFIG') or 'default')

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'User': User, 'Violation': Violation}

if __name__ == '__main__':
    # Create static/qrcodes directory if it doesn't exist
    os.makedirs(app.config['QR_FOLDER'], exist_ok=True)
    app.run()
