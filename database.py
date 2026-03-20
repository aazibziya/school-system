import sqlite3

DB = "school.db"

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS classes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        section TEXT NOT NULL
    )''')
    c.execute('''CREATE TABLE IF NOT EXISTS teachers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        subject TEXT NOT NULL,
        email TEXT
    )''')
    c.execute('''CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        roll_no TEXT NOT NULL,
        class_id INTEGER,
        age INTEGER,
        FOREIGN KEY(class_id) REFERENCES classes(id)
    )''')
    c.execute('''CREATE TABLE IF NOT EXISTS grades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        subject TEXT NOT NULL,
        marks INTEGER,
        total INTEGER DEFAULT 100,
        FOREIGN KEY(student_id) REFERENCES students(id)
    )''')
    conn.commit()
    conn.close()

# ---- CLASSES ----
def get_classes():
    conn = get_db()
    rows = conn.execute("SELECT * FROM classes ORDER BY name").fetchall()
    conn.close()
    return rows

def add_class(name, section):
    conn = get_db()
    conn.execute("INSERT INTO classes (name, section) VALUES (?,?)", (name, section))
    conn.commit()
    conn.close()

def delete_class(id):
    conn = get_db()
    conn.execute("DELETE FROM classes WHERE id=?", (id,))
    conn.commit()
    conn.close()

# ---- TEACHERS ----
def get_teachers():
    conn = get_db()
    rows = conn.execute("SELECT * FROM teachers ORDER BY name").fetchall()
    conn.close()
    return rows

def add_teacher(name, subject, email):
    conn = get_db()
    conn.execute("INSERT INTO teachers (name, subject, email) VALUES (?,?,?)", (name, subject, email))
    conn.commit()
    conn.close()

def delete_teacher(id):
    conn = get_db()
    conn.execute("DELETE FROM teachers WHERE id=?", (id,))
    conn.commit()
    conn.close()

# ---- STUDENTS ----
def get_students():
    conn = get_db()
    rows = conn.execute('''
        SELECT s.*, c.name as class_name, c.section
        FROM students s LEFT JOIN classes c ON s.class_id = c.id
        ORDER BY s.name
    ''').fetchall()
    conn.close()
    return rows

def get_student(id):
    conn = get_db()
    row = conn.execute("SELECT * FROM students WHERE id=?", (id,)).fetchone()
    conn.close()
    return row

def add_student(name, roll_no, class_id, age):
    conn = get_db()
    conn.execute("INSERT INTO students (name, roll_no, class_id, age) VALUES (?,?,?,?)",
                 (name, roll_no, class_id, age))
    conn.commit()
    conn.close()

def delete_student(id):
    conn = get_db()
    conn.execute("DELETE FROM grades WHERE student_id=?", (id,))
    conn.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()

# ---- GRADES ----
def get_grades(student_id):
    conn = get_db()
    rows = conn.execute("SELECT * FROM grades WHERE student_id=? ORDER BY subject", (student_id,)).fetchall()
    conn.close()
    return rows

def add_grade(student_id, subject, marks, total):
    conn = get_db()
    conn.execute("INSERT INTO grades (student_id, subject, marks, total) VALUES (?,?,?,?)",
                 (student_id, subject, marks, total))
    conn.commit()
    conn.close()

def delete_grade(id):
    conn = get_db()
    conn.execute("DELETE FROM grades WHERE id=?", (id,))
    conn.commit()
    conn.close()

def get_report(student_id):
    conn = get_db()
    student = conn.execute('''
        SELECT s.*, c.name as class_name, c.section
        FROM students s LEFT JOIN classes c ON s.class_id = c.id
        WHERE s.id=?
    ''', (student_id,)).fetchone()
    grades = conn.execute("SELECT * FROM grades WHERE student_id=?", (student_id,)).fetchall()
    conn.close()
    total_marks   = sum(g["marks"] for g in grades)
    total_max     = sum(g["total"] for g in grades)
    percentage    = round((total_marks / total_max * 100), 2) if total_max > 0 else 0
    if percentage >= 90: grade = "A+"
    elif percentage >= 75: grade = "A"
    elif percentage >= 60: grade = "B"
    elif percentage >= 45: grade = "C"
    elif percentage >= 33: grade = "D"
    else: grade = "F"
    return student, grades, total_marks, total_max, percentage, grade
