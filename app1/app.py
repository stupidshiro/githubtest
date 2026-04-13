from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", title="Home")

@app.route("/about")
def about():
    return render_template("about.html", title="About")

@app.route("/page1")
def page1():
    return render_template("page1.html", title="Page 1")

@app.route("/page2")
def page2():
    return render_template("page2.html", title="Page 2")

@app.route("/page3")
def page3():
    return render_template("page3.html", title="Page 3")

if __name__ == "__main__":
    app.run(debug=True)

