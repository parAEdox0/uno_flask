from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")
        # You can handle it here (save to db, print, etc.)
        print(f"Name: {name}, Email: {email}, Message: {message}")
        return f"Thanks {name}, we got your message!"
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
