import os
import json
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def load_data():
    if os.path.exists("problems.json"):
        with open("problems.json", "r") as file:
            data = json.load(file)
    else:
        data = []

    return data

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/log", methods=["GET", "POST"])
def log_problem():
    if request.method == "POST":
        problem = request.form["problem"]
        topic = request.form["topic"]
        min_spent = request.form["min_spent"]
        reason_missed = request.form["reason_missed"]

        entry = {"problem": problem,
                    "topic": topic,
                    "min_spent": int(min_spent),
                    "reason_missed": reason_missed}

        data = load_data()
        data.append(entry)

        with open("problems.json", "w") as file:
            json.dump(data, file)

        return redirect(url_for("log_problem"))

    return render_template("log_problem.html")

@app.route("/stats")
def stats():
    data = load_data()
    not_know = 0
    rushed = 0
    misread = 0

    total_min = 0
    for entry in data:
        if entry['reason_missed'] == "not_know":
            not_know += 1
        elif entry['reason_missed'] == "rushed":
            rushed += 1
        elif entry['reason_missed'] == "misread":
            misread += 1

        total_min += entry['min_spent']

    return render_template("stats.html", not_know=not_know, rushed=rushed, misread=misread, total_min=total_min)

if __name__ == "__main__":
    app.run(debug=True)