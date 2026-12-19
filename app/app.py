
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "project": "Automated CI/CD Pipeline",
        "message": "Welcome to my DevOps project!",
        "status": "running"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })

@app.route("/about")
def about():
    return jsonify({
        "project": "DevOps Automation",
        "technologies": [
            "Python",
            "Flask",
            "Docker",
            "Kubernetes"
        ]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
