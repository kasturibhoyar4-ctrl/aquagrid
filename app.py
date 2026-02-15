from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/advanced")
def advanced():
    return render_template("advanced.html")

if __name__ == "__main__":
    app.run()