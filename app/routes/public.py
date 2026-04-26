from flask import Blueprint, render_template, redirect, url_for
from app.models import Violation

public_bp = Blueprint('public', __name__)

@public_bp.route('/')
def index():
    # Redirect root to login page
    return redirect(url_for('auth.login'))

@public_bp.route('/violation/<violation_id>')
def view_status(violation_id):
    violation = Violation.query.filter_by(id=violation_id).first_or_404()
    return render_template('public/status.html', violation=violation)
