from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    my_name = "Taro"
    tasks = ["A", "B", "C"]
    return render_template("index.html", username = my_name, tasks = tasks)