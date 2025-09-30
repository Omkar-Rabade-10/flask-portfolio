from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Required for flash messages

# Home Page
@app.route("/")
def index():
    return render_template("index.html")

# About Page
@app.route("/about")
def about():
    return render_template("about.html")

# Projects Page
@app.route("/projects")
def projects():
    return render_template("projects.html")

# Contact Form Handling
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        # For now just print to console (can connect to DB or email later)
        print(f"Message from {name} ({email}): {message}")
        flash("Thank you for reaching out! I’ll get back to you soon.")
        return redirect(url_for("contact"))

    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)
