from flask import Flask
from flask_cors import CORS
import os

from routes.road_routes import road_bp
from routes.driver_routes import driver_bp
from routes.user_routes import user_bp
from routes.emergency_routes import emergency_bp
from database.db import init_db

app = Flask(__name__)
CORS(app)

app.config["UPLOAD_FOLDER"] = "uploads"
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

init_db()

app.register_blueprint(road_bp)
app.register_blueprint(driver_bp)
app.register_blueprint(user_bp)
app.register_blueprint(emergency_bp)


@app.route("/")
def home():
    return "🚀 Road Safety AI Backend Running"


if __name__ == "__main__":
    app.run(debug=True)