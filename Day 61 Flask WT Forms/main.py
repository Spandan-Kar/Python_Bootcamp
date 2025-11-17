# Flask WTF
# Creating form
from flask import Flask, render_template
from flask import request, flash, redirect, url_for


from flask_wtf import Form
from wtforms import StringField, PasswordField, IntegerField, TextAreaField, RadioField, SubmitField
from wtforms.validators import ValidationError, DataRequired

class RegistrationForm(Form):
    name = StringField(label='Username',validators=[DataRequired()])
    password = PasswordField(label='Password',validators=[DataRequired()])
    phone_no = IntegerField(label='Mobile Number',validators=[DataRequired()])
    gender = RadioField(label='Gender', choices=['Male','Female'])
    address = TextAreaField(label='Address')
    age = IntegerField(label='Age')
    submit = SubmitField('Send')

app = Flask(__name__)
app.secret_key = 'anika555'

@app.route('/')
def home():
    return render_template('home.html')

#registration form
@app.route('/registration')
def registrationForm():
    spandan = RegistrationForm()
    if spandan.validate() == 'False':
        flash('Please fill out this field')
    else:
        return redirect(url_for('successformsubmission'))

@app.route('/successformsubmission')
def successformsubmission():
    return render_template('successformsubmission.html', username=request.form['name'])



if __name__ == '__main__':
    app.run(debug=True)