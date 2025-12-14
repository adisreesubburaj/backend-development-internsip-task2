from datetime import datetime

def create_event_object(title, description, date, location, max_seats):
    return {
        "title": title,
        "description": description,
        "date": date,
        "location": location,
        "max_seats": max_seats,
        "created_at": datetime.utcnow()
    }
