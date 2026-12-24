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

@app.route("/sem01.html")
def sem01():
    return render_template("sem01.html")

if __name__ == "__main__":
    app.run(debug=True)
