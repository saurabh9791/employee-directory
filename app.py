from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    employees = [
        {"name":"John","dept":"IT"},
        {"name":"Sarah","dept":"Finance"},
        {"name":"Mike","dept":"HR"}
    ]

    return render_template("index.html",
                           employees=employees)

if __name__ == '__main__':
    app.run(host='0.0.0.0')