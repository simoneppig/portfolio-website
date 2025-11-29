from flask import Flask, redirect

app = Flask(__name__)

@app.route("/", methods=["GET"])
def landing_page():
    return redirect(location="https://linkedin.com/in/simoneppig", code=302)