import os
import base64
import asyncio
import websockets
import json
from dotenv import load_dotenv

load_dotenv()
DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")

DEEPGRAM_WS_ENDPOINT = (
    f"wss://api.deepgram.com/v1/listen"
    f"?model=nova-3"
    f"&encoding=linear16"
    f"&sample_rate=16000"
    f"&channels=1"
)

# Deepgram expects raw audio bytes in 16-bit PCM (linear16) format
async def transcribe_audio_stream(audio_chunk):
    headers = {
        "Authorization": f"Token {DEEPGRAM_API_KEY}",
        "Content-Type": "application/json"
    }

    transcript = ""

    async with websockets.connect(DEEPGRAM_WS_ENDPOINT, extra_headers=headers) as ws:
        # Send the audio chunk
        await ws.send(audio_chunk)

        try:
            async for message in ws:
                data = json.loads(message)
                if 'channel' in data and 'alternatives' in data['channel']:
                    alt = data['channel']['alternatives'][0]
                    if alt.get('transcript'):
                        transcript = alt['transcript']
                        print("Deepgram Transcript:", transcript)
                        break  # End after first full transcript
        except Exception as e:
            print("Deepgram error:", e)

    return transcript









# import asyncio
# import websockets
# import json
# import os

# async def stream_to_deepgram(audio_stream):
#     async with websockets.connect(
#         "wss://api.deepgram.com/v1/listen",
#         extra_headers={"Authorization": f"Token {os.getenv('DEEPGRAM_API_KEY')}"}
#     ) as ws:
#         await ws.send(json.dumps({"type": "start", "language": "en-US"}))

#         async for chunk in audio_stream:
#             await ws.send(chunk)
#             result = await ws.recv()
#             print(json.loads(result))
