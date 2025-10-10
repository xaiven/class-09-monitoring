from flask import Flask
import os
import time
import random
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST


app = Flask(__name__)
@app.route('/')
def root():
    return f"Hello from Flask App! PID:{os.getpid()}"

@app.route("/metrics")
def metrics():
    return generate_latest()

# simple metric endpoint (optional)
@app.route('/health')
def health():
    return "OK"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
