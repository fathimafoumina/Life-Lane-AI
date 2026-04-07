from flask import Blueprint, request, jsonify, current_app
import os

from utils.predict import predict_pothole, predict_lighting
from utils.contacts import get_municipal_contact
from utils.gps import parse_location

road_bp = Blueprint("road_bp", __name__)


@road_bp.route("/analyze-road", methods=["POST"])
def analyze_road():
    try:
        if "image" not in request.files:
            return jsonify({"error": "No image uploaded"}), 400

        file = request.files["image"]
        filepath = os.path.join(current_app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        lat = request.form.get("lat")
        lng = request.form.get("lng")
        lat, lng = parse_location(lat, lng)

        lighting_input = [1] * 10
        pothole = predict_pothole(filepath)
        lighting = predict_lighting(lighting_input)

        if pothole == "pothole" or lighting == "poor_light":
            contact = get_municipal_contact(lat, lng)
            return jsonify({
                "type": "road_issue",
                "pothole": pothole,
                "lighting": lighting,
                "action": "road_alert",
                "message": "Show danger symbol on Google Maps",
                "lat": lat,
                "lng": lng,
                "municipality": contact["municipality"],
                "municipal_number": contact["municipal_number"]
            })

        return jsonify({
            "type": "road_issue",
            "pothole": pothole,
            "lighting": lighting,
            "action": "safe",
            "message": "No major road risk detected",
            "lat": lat,
            "lng": lng
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500