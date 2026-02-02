from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# -----------------------------------
# Database Connection Function
# -----------------------------------
def connect_db():
    return sqlite3.connect("students.db")


# -----------------------------------
# Create Table (Runs Only Once)
# -----------------------------------
def create_table():
    conn = connect_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)
    conn.close()

create_table()


# -----------------------------------
# HOME PAGE - Show All Students
# -----------------------------------
@app.route("/")
def home():
    conn = connect_db()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return render_template("index.html", students=students)


# -----------------------------------
# ADD STUDENT
# -----------------------------------
@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form["name"]
        course = request.form["course"]

        conn = connect_db()
        conn.execute(
            "INSERT INTO students (name, course) VALUES (?, ?)",
            (name, course)
        )
        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add.html")


# -----------------------------------
# DELETE STUDENT
# -----------------------------------
@app.route("/delete/<int:id>")
def delete_student(id):
    conn = connect_db()
    conn.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect("/")


# -----------------------------------
# EDIT / UPDATE STUDENT
# -----------------------------------
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):
    conn = connect_db()

    # If form is submitted (Update Student)
    if request.method == "POST":
        name = request.form["name"]
        course = request.form["course"]

        conn.execute(
            "UPDATE students SET name=?, course=? WHERE id=?",
            (name, course, id)
        )
        conn.commit()
        conn.close()

        return redirect("/")

    # If GET request (Open Edit Page)
    student = conn.execute(
        "SELECT * FROM students WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()
    return render_template("edit.html", student=student)


# -----------------------------------
# Run Flask App
# -----------------------------------
if __name__ == "__main__":
    app.run(debug=True, port=8000)
