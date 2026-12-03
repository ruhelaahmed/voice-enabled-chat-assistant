# twilio_handler.py

from fastapi import APIRouter, Request, Form
from fastapi.responses import PlainTextResponse
import os
import uuid
from livekit import rtc
from restaurant_config import get_restaurant_context

router = APIRouter()

@router.post("/twilio/voice", response_class=PlainTextResponse)
async def handle_twilio_call(
    From: str = Form(...),
    To: str = Form(...)
):
    print(f" Incoming call from {From} to {To}")

    # Use caller number to fetch restaurant context
    restaurant = get_restaurant_context(From)
    if not restaurant:
        return """<?xml version="1.0" encoding="UTF-8"?>
        <Response><Say>Unknown restaurant. Goodbye.</Say></Response>"""

    # Create a unique room for the call
    room_name = f"{restaurant['id']}-{uuid.uuid4().hex[:6]}"

    # Normally: notify your livekit agent to join this room
    # For now: assume it's always listening to 'demo-room'

    # Generate SIP URI or websocket for client to connect (mocked)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
    <Response>
        <Say>Connecting you to {restaurant['name']}.</Say>
        <Connect>
            <Room>{room_name}</Room>
        </Connect>
    </Response>
    """
