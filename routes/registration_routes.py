from flask import Blueprint, jsonify, request, current_app

registration_bp = Blueprint("registration_bp", __name__)

@registration_bp.route("/registrations", methods=["GET"])
def get_registrations():
    db = current_app.config['db']
    registrations = list(db.registrations.find())

    # Convert ObjectId to string for frontend
    for r in registrations:
        r["_id"] = str(r["_id"])
    
    return jsonify(registrations)


# Register user for an event (POST)
@registration_bp.route("/registrations", methods=["POST"])
def register_user():
    data = request.get_json()
    print("RECEIVED DATA:", data)  # DEBUG

    if not data:
        return jsonify({"error": "No data received"}), 400

    db = current_app.config['db']
    db.registrations.insert_one(data)

    return jsonify({"message": "User registered successfully"})


from bson import ObjectId

@registration_bp.route("/registrations/<registration_id>", methods=["DELETE"])
def delete_registration(registration_id):
    db = current_app.config['db']

    # Convert string ID → MongoDB ObjectId
    try:
        obj_id = ObjectId(registration_id)
    except:
        return jsonify({"error": "Invalid registration ID"}), 400

    # Delete entry
    result = db.registrations.delete_one({"_id": obj_id})

    if result.deleted_count == 1:
        return jsonify({"message": "Registration deleted successfully"})
    else:
        return jsonify({"error": "Registration not found"}), 404

from bson import ObjectId

@registration_bp.route("/registrations/<registration_id>", methods=["PUT"])
def update_registration(registration_id):
    db = current_app.config['db']
    data = request.get_json()

    # --- VALIDATION ---
    required_fields = ["name", "email", "event", "phone"]
    for field in required_fields:
        if field not in data or data[field].strip() == "":
            return jsonify({"error": f"{field} is required"}), 400

    # Convert string ID → ObjectId
    try:
        obj_id = ObjectId(registration_id)
    except:
        return jsonify({"error": "Invalid registration ID"}), 400

    # Update in DB
    result = db.registrations.update_one(
        {"_id": obj_id},
        {"$set": data}
    )

    if result.matched_count == 0:
        return jsonify({"error": "Registration not found"}), 404

    return jsonify({"message": "Registration updated successfully"})
