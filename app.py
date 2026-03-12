from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET","POST"])
def login():

    if request.method == "POST":
        return redirect(url_for("home"))

    return render_template("login.html")


@app.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":
        return redirect(url_for("home"))

    return render_template("register.html")


@app.route("/home")
def home():
    return render_template("home.html")


# Resume upload route
@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["resume"]

    if file:
        path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(path)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)