from flask import Flask, jsonify
import os
import socket
import datetime

app = Flask(__name__)


@app.route("/")
def index():
    return """
    <h1>Flask Docker Test App</h1>
    <ul>
        <li><a href="/health">/health</a> — статус приложения</li>
        <li><a href="/info">/info</a> — информация о контейнере</li>
        <li>/multiply/&lt;a&gt;/&lt;b&gt; — произведение a * b</li>
        <li>/divide/&lt;a&gt;/&lt;b&gt; — частное a / b</li>
    </ul>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z"
    })


@app.route("/multiply/<float:a>/<float:b>")
@app.route("/multiply/<int:a>/<int:b>")
def multiply(a, b):
    return jsonify({
        "operation": "multiply",
        "a": a,
        "b": b,
        "result": a * b
    })


@app.route("/divide/<float:a>/<float:b>")
@app.route("/divide/<int:a>/<int:b>")
def divide(a, b):
    if b == 0:
        return jsonify({"error": "division by zero"}), 400
    return jsonify({
        "operation": "divide",
        "a": a,
        "b": b,
        "result": a / b
    })


@app.route("/info")
def info():
    return jsonify({
        "hostname": socket.gethostname(),
        "environment": os.environ.get("APP_ENV", "development"),
        "python_version": os.popen("python --version").read().strip(),
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z"
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
