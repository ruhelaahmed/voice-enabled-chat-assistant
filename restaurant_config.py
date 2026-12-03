# restaurant_config.py

RESTAURANT_MAP = {
    "+1234567890": {  # Twilio number A
        "id": "resto001",
        "name": "Tasty Bites",
        "location": "New York",
        "menu": ["burger", "fries", "soda"]
    },
    "+1987654321": {  # Twilio number B
        "id": "resto002",
        "name": "Spicy Grill",
        "location": "San Francisco",
        "menu": ["shawarma", "falafel", "lemonade"]
    }
}

def get_restaurant_context(caller_number: str):
    return RESTAURANT_MAP.get(caller_number)

