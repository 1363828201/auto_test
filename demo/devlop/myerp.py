from flask import Flask, render_template

app = Flask(__name__)


@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/index", methods=["POST"])
def index():
    return render_template("index.html")

@app.route("/sell")
def sell():
    return render_template("sell.html")

if __name__ == '__main__':
    app.run()