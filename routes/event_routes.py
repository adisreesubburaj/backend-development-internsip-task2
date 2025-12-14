from flask import Blueprint, jsonify, current_app

event_bp = Blueprint("event_bp", __name__)

# Get all events
@event_bp.route("/events", methods=["GET"])
def get_events():
    db = current_app.config['db']  # get db from app config
    events = list(db.events.find({}, {"_id": 0}))  # fetch all events
    return jsonify(events)

# Get event by ID
@event_bp.route("/events/<event_id>", methods=["GET"])
def get_event(event_id):
    db = current_app.config['db']
    event = db.events.find_one({"id": event_id}, {"_id": 0})
    if event:
        return jsonify(event)
    else:
        return jsonify({"error": "Event not found"}), 404
