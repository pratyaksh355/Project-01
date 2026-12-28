from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/sem.html")
def semesters():
    return render_template("sem.html")

@app.route("/year01.html")
def year01():
    return render_template("year01.html")

@app.route("/Subject.html")
def subjects():
    return render_template("Subject.html")

@app.route("/SubjectCE01.html")
def subjectsCE01():
    return render_template("SubjectCE01.html")

@app.route("/semCE.html")
def semCE():
    return render_template("semCE.html")

@app.route("/yearCE.html")
def yearCE():
    return render_template("yearCE.html")


if __name__ == "__main__":
    app.run(debug=True)
