from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
 
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
 
db = SQLAlchemy(app)
 
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
 
@app.route('/')
def home():
    search = request.args.get('search', '')
    if search:
        students = Student.query.filter(Student.name.ilike(f'%{search}%')).all()
    else:
        students = Student.query.all()
    return render_template('index.html', students=students, search=search)
 
@app.route('/add', methods=['GET', 'POST'])
def add_student():
    error = ''
    if request.method == 'POST':
        name = request.form['name'].strip()
        department = request.form['department'].strip()
        age = request.form['age'].strip()
 
        if not name or not department or not age:
            error = 'All fields are required.'
        elif not age.isdigit():
            error = 'Age must be a number.'
        else:
            student = Student(name=name, department=department, age=int(age))
            db.session.add(student)
            db.session.commit()
            return redirect(url_for('home'))
 
    return render_template('form.html', title='Add Student', student=None, error=error)
 
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    student = Student.query.get_or_404(id)
    error = ''
 
    if request.method == 'POST':
        name = request.form['name'].strip()
        department = request.form['department'].strip()
        age = request.form['age'].strip()
 
        if not name or not department or not age:
            error = 'All fields are required.'
        elif not age.isdigit():
            error = 'Age must be a number!!!'
        else:
            student.name = name
            student.department = department
            student.age = int(age)
            db.session.commit()
            return redirect(url_for('home'))
 
    return render_template('form.html', title='Edit Student', student=student, error=error)
 
@app.route('/delete/<int:id>')
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('home'))
 
@app.route('/init-db')
def init_db():
    db.drop_all()
    db.create_all()
    sample_students = [
        Student(name='Arun', department='CSE', age=20),
        Student(name='Meena', department='ECE', age=21),
        Student(name='Karthik', department='IT', age=19)
    ]
    db.session.add_all(sample_students)
    db.session.commit()
    return redirect(url_for('home'))
 
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

