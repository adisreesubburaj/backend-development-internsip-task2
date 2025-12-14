from datetime import datetime
from bson import ObjectId

def create_registration_object(name, email, event_id):
    return {
        "name": name,
        "email": email,
        "event_id": ObjectId(event_id),
        "registered_at": datetime.utcnow()
    }
