from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Employee Directory</h1><p>Saurabh - IT Operations</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)