from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__, template_folder='Templates')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///employee.db'#employee database
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
app.app_context().push()

class Employee(db.Model):
    SNo = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(500), nullable=False)

# Create DB tables after models are defined
db.create_all()

@app.route('/',methods=['GET','POST'])
def home():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        employee = Employee(name = name, email = email)
        db.session.add(employee)
        db.session.commit()
    allemployee = Employee.query.all()
    return render_template("home.html", allemployee = allemployee)

@app.route("/delete/<int:SNo>")
def delete(SNo):
    employee = Employee.query.filter_by(SNo=SNo).first()
    db.session.delete(employee)
    db.session.commit()
    return redirect("/")

@app.route("/update/<int:SNo>", methods = ['GET', 'POST'])
def update(SNo):
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        employee = Employee.query.filter_by(SNo=SNo).first()
        employee.name = name
        employee.email = email
        db.session.add(employee)
        db.session.commit()
        return redirect("/")
    employee = Employee.query.filter_by(SNo=SNo).first()
    return render_template("update.html", employee = employee)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True) 