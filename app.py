
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Hellos World from Platform Engineering! from VCET"


@app.route("/health")
def health():
    return {
        "application": "Platform Engineering Demo",
        "status": "UPjufjffuf"
    }


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
