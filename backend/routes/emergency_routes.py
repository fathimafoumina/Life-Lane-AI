from flask import Blueprint, request, jsonify
from utils.contacts import get_ambulance_contact
from database.db import get_user
from utils.gps import parse_location

emergency_bp = Blueprint("emergency_bp", __name__)


@emergency_bp.route("/emergency", methods=["POST"])
def emergency():
    try:
        data = request.get_json() or {}

        user_id = data.get("user_id")
        lat = data.get("lat")
        lng = data.get("lng")
        lat, lng = parse_location(lat, lng)

        ambulance = get_ambulance_contact()
        user = get_user(user_id) if user_id else None

        return jsonify({
            "message": "Emergency activated",
            "ambulance_number": ambulance["ambulance_number"],
            "emergency_contact_name": user.get("emergency_contact_name") if user else None,
            "emergency_contact_phone": user.get("emergency_contact_phone") if user else None,
            "lat": lat,
            "lng": lng
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500