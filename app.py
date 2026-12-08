from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to my Flask DevOps project - Version 2!",
        "application": "Flask",
        "environment": "AWS EKS",
        "version": "2",
        "status": "Running"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "version": "2"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
