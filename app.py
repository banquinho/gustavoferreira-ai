from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello, world!</h1><p>This is gustavoferreira.ai</p>"

if __name__ == "__main__":
    app.run(debug=True)
