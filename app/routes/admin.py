from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app import db
from app.models import Violation
from app.forms import ViolationForm
from app.utils.qr_generator import generate_violation_qr

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
@login_required
def dashboard():
    page = request.args.get('page', 1, type=int)
    status_filter = request.args.get('status')
    
    query = Violation.query
    if status_filter:
        query = query.filter_by(status=status_filter)
        
    violations = query.order_by(Violation.date.desc()).paginate(page=page, per_page=10, error_out=False)
    return render_template('admin/dashboard.html', violations=violations, current_status=status_filter)

@admin_bp.route('/violation/add', methods=['GET', 'POST'])
@login_required
def add_violation():
    form = ViolationForm()
    if form.validate_on_submit():
        violation = Violation(
            vehicle_number=form.vehicle_number.data,
            violation_type=form.violation_type.data,
            location=form.location.data,
            fine_amount=form.fine_amount.data,
            status=form.status.data
        )
        db.session.add(violation)
        db.session.commit()
        
        # Now that we have the ID, generate QR code
        public_url = url_for('public.view_status', violation_id=violation.id, _external=True)
        qr_filename = generate_violation_qr(violation.id, public_url)
        
        violation.qr_code_path = qr_filename
        db.session.commit()
        
        flash('Violation recorded successfully.', 'success')
        return redirect(url_for('admin.dashboard'))
        
    return render_template('admin/add_violation.html', form=form)

@admin_bp.route('/violation/<violation_id>/update', methods=['POST'])
@login_required
def update_status(violation_id):
    violation = Violation.query.get_or_404(violation_id)
    new_status = request.form.get('status')
    
    if new_status in ['Paid', 'Unpaid']:
        violation.status = new_status
        db.session.commit()
        flash(f'Status updated to {new_status}.', 'success')
    else:
        flash('Invalid status update.', 'danger')
        
    return redirect(url_for('admin.dashboard'))
