from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# ===========================
# DATABASE SETUP
# ===========================
# Tell Flask where to save the database file
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Connect SQLAlchemy to our Flask app
db = SQLAlchemy(app)


# ===========================
# DATABASE MODEL (TABLE)
# ===========================
# This class = one table in the database
# Each variable = one column in the table

class Student(db.Model):
    id       = db.Column(db.Integer, primary_key=True)
    name     = db.Column(db.String(100), nullable=False)
    email    = db.Column(db.String(100), nullable=False)
    age      = db.Column(db.Integer, nullable=False)
    course   = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f"Student: {self.name}"


# ===========================
# CREATE TABLE IN DATABASE
# ===========================
with app.app_context():
    db.create_all()
    print("Database tables created!")


# ===========================
# ROUTES — CRUD OPERATIONS
# ===========================
# CRUD = Create, Read, Update, Delete
# These are the 4 things you do with ANY database
# in ANY company, ANY project, FOREVER!


# READ — Show all students
@app.route("/")
def index():
    # Get ALL students from database
    all_students = Student.query.all()
    return render_template("index.html", students=all_students)


# CREATE — Show form to add student
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        # Get data from form
        name   = request.form["name"]
        email  = request.form["email"]
        age    = request.form["age"]
        course = request.form["course"]

        # Create new Student object
        new_student = Student(
            name=name,
            email=email,
            age=int(age),
            course=course
        )

        # Save to database
        db.session.add(new_student)
        db.session.commit()

        # Go back to home page
        return redirect(url_for("index"))

    return render_template("add.html")


# UPDATE — Edit existing student
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    # Find student by their id
    student = Student.query.get_or_404(id)

    if request.method == "POST":
        # Update their details
        student.name   = request.form["name"]
        student.email  = request.form["email"]
        student.age    = request.form["age"]
        student.course = request.form["course"]

        # Save changes
        db.session.commit()
        return redirect(url_for("index"))

    return render_template("edit.html", student=student)


# DELETE — Remove a student
@app.route("/delete/<int:id>")
def delete(id):
    # Find student by id
    student = Student.query.get_or_404(id)

    # Delete them
    db.session.delete(student)
    db.session.commit()

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)