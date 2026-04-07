from flask import Blueprint, request, jsonify, current_app
import os

from utils.predict import predict_drowsiness
from utils.contacts import get_ambulance_contact
from utils.gps import parse_location

driver_bp = Blueprint("driver_bp", __name__)


@driver_bp.route("/analyze-driver", methods=["POST"])
def analyze_driver():
    try:
        if "image" not in request.files:
            return jsonify({"error": "No image uploaded"}), 400

        file = request.files["image"]
        filepath = os.path.join(current_app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        lat = request.form.get("lat")
        lng = request.form.get("lng")
        lat, lng = parse_location(lat, lng)

        drowsiness = predict_drowsiness(filepath)

        if drowsiness == "drowsy":
            ambulance = get_ambulance_contact()
            return jsonify({
                "type": "driver_issue",
                "drowsiness": drowsiness,
                "action": "driver_alert",
                "message": "Play warning sound and activate emergency",
                "alarm": "on",
                "emergency": "activated",
                "ambulance_number": ambulance["ambulance_number"],
                "lat": lat,
                "lng": lng
            })

        return jsonify({
            "type": "driver_issue",
            "drowsiness": drowsiness,
            "action": "safe",
            "message": "Driver condition normal",
            "alarm": "off",
            "emergency": "not_activated",
            "lat": lat,
            "lng": lng
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500