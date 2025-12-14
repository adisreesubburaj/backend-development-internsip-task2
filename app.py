from flask import Flask
from pymongo import MongoClient
from flask_cors import CORS   # <--- ADD THIS

from routes.event_routes import event_bp
from routes.registration_routes import registration_bp

app = Flask(__name__)
CORS(app)   # <--- VERY IMPORTANT

client = MongoClient("mongodb://localhost:27017/")
app.config['db'] = client["event_registration_system"]

app.register_blueprint(event_bp)
app.register_blueprint(registration_bp)

@app.route("/")
def home():
    return "Task 2 Backend + MongoDB Connected!"

if __name__ == "__main__":
    app.run(debug=True)
