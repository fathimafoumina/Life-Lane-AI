from flask import Blueprint, request, jsonify
from database.db import create_user, get_user

user_bp = Blueprint("user_bp", __name__)


@user_bp.route("/create-user", methods=["POST"])
def create_user_route():
    try:
        data = request.get_json()

        if not data or not data.get("name"):
            return jsonify({"error": "Name is required"}), 400

        user_id = create_user(data)

        return jsonify({
            "message": "User profile created successfully",
            "user_id": user_id
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@user_bp.route("/get-user/<int:user_id>", methods=["GET"])
def get_user_route(user_id):
    try:
        user = get_user(user_id)

        if not user:
            return jsonify({"error": "User not found"}), 404

        return jsonify(user)

    except Exception as e:
        return jsonify({"error": str(e)}), 500