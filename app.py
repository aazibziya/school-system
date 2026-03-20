from flask import Flask, render_template, request, redirect, url_for, flash
from database import *

app = Flask(__name__)
app.secret_key = "school_secret_123"
init_db()

# ---- HOME ----
@app.route("/")
def index():
    students = get_students()
    teachers = get_teachers()
    classes  = get_classes()
    return render_template("index.html",
        total_students=len(students),
        total_teachers=len(teachers),
        total_classes=len(classes))

# ---- CLASSES ----
@app.route("/classes", methods=["GET", "POST"])
def classes():
    if request.method == "POST":
        add_class(request.form["name"], request.form["section"])
        flash("Class added!", "success")
        return redirect(url_for("classes"))
    return render_template("classes.html", classes=get_classes())

@app.route("/classes/delete/<int:id>")
def delete_class_route(id):
    delete_class(id)
    flash("Class deleted!", "success")
    return redirect(url_for("classes"))

# ---- TEACHERS ----
@app.route("/teachers", methods=["GET", "POST"])
def teachers():
    if request.method == "POST":
        add_teacher(request.form["name"], request.form["subject"], request.form["email"])
        flash("Teacher added!", "success")
        return redirect(url_for("teachers"))
    return render_template("teachers.html", teachers=get_teachers())

@app.route("/teachers/delete/<int:id>")
def delete_teacher_route(id):
    delete_teacher(id)
    flash("Teacher deleted!", "success")
    return redirect(url_for("teachers"))

# ---- STUDENTS ----
@app.route("/students", methods=["GET", "POST"])
def students():
    if request.method == "POST":
        add_student(request.form["name"], request.form["roll_no"],
                    int(request.form["class_id"]), int(request.form["age"]))
        flash("Student added!", "success")
        return redirect(url_for("students"))
    return render_template("students.html", students=get_students(), classes=get_classes())

@app.route("/students/delete/<int:id>")
def delete_student_route(id):
    delete_student(id)
    flash("Student deleted!", "success")
    return redirect(url_for("students"))

# ---- GRADES ----
@app.route("/grades/<int:student_id>", methods=["GET", "POST"])
def grades(student_id):
    if request.method == "POST":
        add_grade(student_id, request.form["subject"],
                  int(request.form["marks"]), int(request.form["total"]))
        flash("Grade added!", "success")
        return redirect(url_for("grades", student_id=student_id))
    student = get_student(student_id)
    return render_template("grades.html", student=student, grades=get_grades(student_id))

@app.route("/grades/delete/<int:id>/<int:student_id>")
def delete_grade_route(id, student_id):
    delete_grade(id)
    flash("Grade deleted!", "success")
    return redirect(url_for("grades", student_id=student_id))

# ---- REPORT CARD ----
@app.route("/report/<int:student_id>")
def report(student_id):
    student, grades, total_marks, total_max, percentage, grade = get_report(student_id)
    return render_template("report.html", student=student, grades=grades,
        total_marks=total_marks, total_max=total_max,
        percentage=percentage, grade=grade)

if __name__ == "__main__":
    app.run(debug=True)
