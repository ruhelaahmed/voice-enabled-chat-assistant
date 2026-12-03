# main.py

from fastapi import FastAPI
from twilio_webhook import router as twilio_router
from deepgram_client import transcribe_audio_stream
from restaurant_config import get_restaurant_context
from llm_handler import generate_response
from tts_handler import get_tts_audio
from db_handler import save_order, delete_order
from dotenv import load_dotenv
import os

app = FastAPI(
    title="AI Voice Agent for Restaurants",
    description="Handles incoming calls via Twilio, LiveKit, Deepgram, OpenAI, and ElevenLabs",
    version="1.0"
)

# Register Twilio webhook router
app.include_router(twilio_router)

# Placeholder for future features (e.g., order logging, health check)
@app.get("/")
def health_check():
    return {"status": "Voice agent is running "}


# Flow:
# - get caller number
# - get restaurant config
# - receive audio → Deepgram
# - GPT response
# - TTS audio
# - Stream back audio to LiveKit
# - Store extracted order









# import openai
# import os
# import mysql
# import mysql.connector
# import mongoengine
# import pymongo
# from dotenv import load_dotenv
# from fastapi import FastAPI, UploadFile, WebSocket
# import asyncio
# from fastapi.middleware.cors import CORSMiddleware

# # Load environment variables from .env file
# load_dotenv(override=True)
# print("Environment variables loaded.")

# # Deciding which database to use depending upon the caller ID
# def get_restaurant_by_phone(phone_number):
#     # will load here from mongoDB
#     return {
#         "name" : res_name,
#         "type" : res_type,
#         "description" : res_description,
#         "menu" : res_menu
#     }

# app = FastAPI()

# openai.api_key = os.getenv("OPENAI_API_KEY")

# # Store orders here
# orders = []

# # WebSocket connections
# admin_connections = set()

# @app.post("/upload-audio/")
# async def upload_audio(file: UploadFile):
#     audio_bytes = await file.read()

#     # Use Whisper to transcribe
#     transcript = openai.Audio.transcribe("whisper-1", file=audio_bytes)
#     user_text = transcript['text']

#     # Now talk to AI
#     prompt = f"Customer says: {user_text}\nYour job is to take his order politely."
#     response = openai.ChatCompletion.create(
#         model="gpt-3.5-turbo",
#         messages=[{"role": "system", "content": "You are a restaurant order assistant."},
#                   {"role": "user", "content": prompt}]
#     )
#     ai_reply = response['choices'][0]['message']['content']

#     # Assume the full order is captured in user_text
#     orders.append(user_text)

#     # Notify all admins
#     await notify_admins(user_text)

#     return {"user_text": user_text, "ai_reply": ai_reply}

# # Admin websocket
# @app.websocket("/ws/admin")
# async def websocket_endpoint(websocket: WebSocket):
#     await websocket.accept()
#     admin_connections.add(websocket)
#     try:
#         while True:
#             await websocket.receive_text()
#     except:
#         admin_connections.remove(websocket)

# async def notify_admins(order):
#     for connection in admin_connections:
#         await connection.send_text(order)

# print("Server is running...")


