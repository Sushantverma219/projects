from flask import Flask,render_template,request,redirect,session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash,check_password_hash
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///verma.db"
app.config['SECRET_KEY'] = 'PROJECTS'

db = SQLAlchemy(app)

class user(db.Model):
    s_no = db.Column(db.Integer,primary_key = True)
    username = db.Column(db.String(200),nullable = False)
    password = db.Column(db.Integer,nullable = False)
    gender = db.Column(db.String,nullable = False)
    created_at = db.Column(db.DateTime , default = datetime.utcnow)

class blog(db.Model):
    id = db.Column(db.Integer,primary_key = True)
    Title = db.Column(db.String(200),nullable = False)
    Description = db.Column(db.Text,nullable = False)
    create_at = db.Column(db.DateTime , default = datetime.utcnow)

     

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    new_blog = blog.query.all()
    return render_template('index.html',new_blog = new_blog, user = session.get('user'))

@app.route("/Registration",methods = ['POST','GET'])
def Registration():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        new_password = generate_password_hash(password = password)
        gender = request.form.get('gender')
        existing_user = user.query.filter_by(username = username).first()
        if not existing_user:
            new_user = user(
            username = username,
            password = new_password,
            gender = gender)
            db.session.add(new_user)
            db.session.commit()
            return redirect('/')
        else:
            return "user already exist,s"

    return render_template("form.html")

@app.route('/Login',methods = ['GET','POST'])
def login():
     if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        gender = request.form.get('gender')
        new_user = user.query.filter_by(username = username,gender = gender).first()
        if new_user and check_password_hash(new_user.password , password):
            session['user'] = username
            return redirect('/')
        else:
            return "id not found"
     return render_template('login.html')
@app.route('/logout')
def logout():
        session.clear()
        return redirect('/')
     
@app.route('/Create',methods = ['POST','GET'])
def create():
        if request.method == 'POST':
            Title = request.form.get('Title')
            Description = request.form.get('Description')
            new_blog = blog(
                 Title = Title,
                 Description = Description
            ) 
            db.session.add(new_blog)
            db.session.commit()
            return redirect('/')

        return render_template('create.html')
     


if __name__ == '__main__':
    app.run(debug = True)
