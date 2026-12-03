from pydub import AudioSegment
import io

def convert_to_pcm16(audio_bytes: bytes, format: str = 'mp3') -> bytes:
    """
    Converts input audio (MP3, WAV, etc.) to raw 16-bit PCM mono, 16kHz.
    Suitable for real-time playback in LiveKit. Livekit expects raw PCM audio not other wise.
    """
    try:
        # Load audio into AudioSegment
        audio = AudioSegment.from_file(io.BytesIO(audio_bytes), format=format)

        # Convert to mono, 16kHz, 16-bit
        audio = audio.set_channels(1)
        audio = audio.set_frame_rate(16000)
        audio = audio.set_sample_width(2)  # 16-bit = 2 bytes/sample

        return audio.raw_data  # Raw PCM bytes
    except Exception as e:
        print("Audio conversion error:", e)
        return b""

# def convert_to_mp3(pcm_bytes: pcm16, sample_rate: int = 16000) -> bytes:
#     """
#     converts raw PCM audio to MP3 format.
#     """
#     try:
#         # create an AudioSegment from raw PCM bytes
#         audio AudioSegment(
#             data=pcm_bytes,
#             sample_rate=sample_rate,
#             sample_width=2,
#             channels=1,
#             channel_order='polyphonic'
            
#         )
#     except Exception as e:
#         print("Audio conversion error:", e)
#         return b""
#     # Export to MP3 format
#     mp3_buffer = io.BytesIO()
#     audio.export(mp3_buffer, format="mp3")
#     mp3_buffer.seek(0) # Reset buffer position to the beginning
#     # This function return the input (PCM) bytes in MP3 format
#     return mp3_buffer.getvalue()

# def get_tts_audio(text: str) -> bytes:
#     """
#     converts text to speech using ElevenLabs API
#     """
#     if not text:
#         return b""
#     else:
#         tts_audio_bytes = b""
