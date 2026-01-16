from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return render_template("home.html")

# Registration Page
@app.route("/register")
def register():
    return render_template("register.html")

# Save Student Data
@app.route("/submit", methods=["POST"])
def submit():
    msg = ""
    try:
        data = (
            request.form["full_name"],
            request.form["email"],
            request.form["phone"],
            request.form["course"],
            request.form["city"]
        )

        with sqlite3.connect("student.db") as con:
            cur = con.cursor()
            cur.execute(
                "INSERT INTO students (full_name,email,phone,course,city) VALUES (?,?,?,?,?)",
                data
            )
            con.commit()
            msg = "Registration Successful!"
    except:
        msg = "Error! Duplicate or missing data."

    return render_template("result.html", message=msg)

# View Students
@app.route("/students")
def students():
    con = sqlite3.connect("student.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()
    return render_template("list.html", rows=rows)

@app.route("/delete/<int:id>")
def delete(id):
    con = sqlite3.connect("student.db")
    cur = con.cursor()
    cur.execute("DELETE FROM students WHERE student_id = ?", (id,))
    con.commit()
    con.close()
    return "Student Deleted Successfully <br><a href='/students'>Go Back</a>"

@app.route("/edit/<int:id>")
def edit(id):
    con = sqlite3.connect("student.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM students WHERE student_id = ?", (id,))
    student = cur.fetchone()
    con.close()
    return render_template("edit.html", student=student)


@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    data = (
        request.form["full_name"],
        request.form["email"],
        request.form["phone"],
        request.form["course"],
        request.form["city"],
        id
    )

    con = sqlite3.connect("student.db")
    cur = con.cursor()
    cur.execute("""
        UPDATE students
        SET full_name=?, email=?, phone=?, course=?, city=?
        WHERE student_id=?
    """, data)
    con.commit()
    con.close()

    return "Student Updated Successfully <br><a href='/students'>View Students</a>"



if __name__ == "__main__":
    app.run(debug=True)
