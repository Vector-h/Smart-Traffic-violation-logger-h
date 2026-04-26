from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, FloatField, SelectField, DateTimeField
from wtforms.validators import DataRequired, Email, Length, NumberRange
from datetime import datetime

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Log In')

class ViolationForm(FlaskForm):
    vehicle_number = StringField('Vehicle Number', validators=[DataRequired(), Length(min=2, max=20)])
    violation_type = SelectField('Violation Type', choices=[
        ('Speeding', 'Speeding'),
        ('Red Light', 'Red Light'),
        ('No Parking', 'No Parking'),
        ('Wrong Way', 'Wrong Way'),
        ('No Helmet', 'No Helmet'),
        ('Other', 'Other')
    ], validators=[DataRequired()])
    location = StringField('Location', validators=[DataRequired(), Length(max=200)])
    fine_amount = FloatField('Fine Amount', validators=[DataRequired(), NumberRange(min=0)])
    status = SelectField('Status', choices=[('Unpaid', 'Unpaid'), ('Paid', 'Paid')], default='Unpaid')
    # Optional field to override date, otherwise handled by model
    # date = DateTimeField('Date (YYYY-MM-DD HH:MM)', format='%Y-%m-%d %H:%M', default=datetime.utcnow)
    submit = SubmitField('Save Violation')
