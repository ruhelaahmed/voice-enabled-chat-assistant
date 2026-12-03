# livekit_agent.py

import os
import asyncio
from dotenv import load_dotenv
from livekit import rtc
from livekit.rtc import Room, TrackPublication
from livekit.rtc import AudioTrack

from deepgram_client import transcribe_audio_stream
from llm_handler import generate_response
from tts_handler import get_tts_audio
from audio_utils import convert_to_pcm16
from restaurant_config import get_restaurant_context

load_dotenv()

LIVEKIT_URL = os.getenv("LIVEKIT_URL")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")

async def run_livekit_agent(room_name: str):
    # Connect to LiveKit room
    room = await room.connect(
        url=LIVEKIT_URL,
        token=rtc.create_access_token(
            api_key=LIVEKIT_API_KEY,
            api_secret=LIVEKIT_API_SECRET,
            identity="voice-agent",
            room=room_name
        )
    )

    print(" LiveKit bot connected to room:", room_name)

    @room.on('track_subscribed')
    async def on_audio_track_subscribed(track, publication: TrackPublication, participant):
        caller_number = participant.identity
        print(" Audio received from:", caller_number)

        # Lookup restaurant context based on caller
        restaurant_context = get_restaurant_context(caller_number)
        if not restaurant_context:
            print(f" Unknown caller number: {caller_number}")
            return

        async for audio_chunk in track.read_chunks():
            try:
                # Convert to PCM
                pcm_audio = convert_to_pcm16(audio_chunk, format='wav')

                # Transcribe
                transcript = await transcribe_audio_stream(pcm_audio)
                print(" Transcript:", transcript)
            except Exception as e:
                print(" Transcription error:", e)
                continue

            if transcript:
                # Get LLM response
                response_text = generate_response(transcript, restaurant=restaurant_context)
                print(" GPT Response:", response_text)

                # Convert to speech
                tts_audio_bytes = get_tts_audio(response_text)

                # Convert ElevenLabs MP3 to PCM for playback
                pcm_response_audio = convert_to_pcm16(tts_audio_bytes, format='mp3')

                # Play the audio response in the room
                await room.play_audio(pcm_response_audio)

    await room.run_forever()

if __name__ == "__main__":
    asyncio.run(run_livekit_agent(room_name="demo-room"))
    # Note: Replace "demo-room" with the actual room name you want to connect to.
    
