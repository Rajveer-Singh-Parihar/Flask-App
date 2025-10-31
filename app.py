from flask import Flask, render_template, request, redirect, url_for, flash
from form import RegistrationForm

app = Flask(__name__)
app.secret_key = "my-secret-key"

@app.route("/")
def home():
    return redirect(url_for("register"))

@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        username = form.username.data
        email = form.email.data
        flash(f"Thanks {username}! Your registration was successful!", "success")
        return redirect(url_for("thankyou", user=username))
    return render_template("register.html", form=form)

@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":
        name = request.form.get("name")
        message = request.form.get("message")
        if not name:
            flash("Name cannot be empty!", "error")
            return redirect(url_for("feedback"))
        flash(f"Thanks {name}, for your feedback!", "success")
        return redirect(url_for("thankyou", user=name))
    return render_template("feedback.html")

@app.route("/thankyou")
def thankyou():
    user = request.args.get("user", "Guest")
    return render_template("thankyou.html", user=user)

if __name__ == "__main__":
    app.run(debug=True)