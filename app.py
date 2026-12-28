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

@app.route("/subject01.html")
def subjects01():
    return render_template("subject01.html")

@app.route("/subjectCE01.html")
def subjectsCE01():
    return render_template("subjectCE01.html")

@app.route("/subjectECE01.html")
def subjectsECE01():
    return render_template("subjectECE01.html")

@app.route("/subjectEE01.html")
def subjectsEE01():
    return render_template("subjectEE01.html")

@app.route("/subjectMECH01.html")
def subjectsMECH01():
    return render_template("subjectMECH01.html")




@app.route("/semCE.html")
def semCE():
    return render_template("semCE.html")

@app.route("/semECE.html")
def semECE():
    return render_template("semECE.html")

@app.route("/semEE.html")
def semEE():
    return render_template("semEE.html")

@app.route("/semMECH.html")
def semMECH():
    return render_template("semMECH.html")


@app.route("/yearCE.html")
def yearCE():
    return render_template("yearCE.html")

@app.route("/yearECE.html")
def yearECE():
    return render_template("yearECE.html")

@app.route("/yearEE.html")
def yearEE():
    return render_template("yearEE.html")

@app.route("/yearMECH.html")
def yearMECH():
    return render_template("yearMECH.html")


if __name__ == "__main__":
    app.run(debug=True)
