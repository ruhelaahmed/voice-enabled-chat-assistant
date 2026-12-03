from dotenv import load_dotenv
import os
from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import (
    openai,
    deepgram,
    silero,
)
import asyncio
from datetime import datetime
from livekit.agents import AutoSubscribe, JobContext, WorkerOptions, cli, llm
# from livekit.agents.pipeline import VoicePipelineAgent
from livekit.plugins.elevenlabs import tts

load_dotenv()

from my_scripts import res_prompt, order_prompt

class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(instructions=res_prompt)


async def entrypoint(ctx: agents.JobContext):
    await ctx.connect()

# Set up the agent session with the required plugins for SST, LLM and TTS
    session = AgentSession(
        stt=deepgram.STT(model="nova-3", language="en-US"),
        llm=openai.LLM(model="gpt-4o"),
        tts=elevenlabs.TTS(),
        vad=silero.VAD.load(),
        
    )

    await session.start(
        room=ctx.room,
        agent=Assistant(),
        # Connect this room with the assistant session with the required plugins
        room_input_options=RoomInputOptions(),
    )

    # start the agent session 
    # Have used the required plugins for SST, LLM and TTS

    await session.generate_reply(
        instructions="Greet the user with 'Hello! Welcome to {res_name}' and offer your assistance."
    )


if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))
    # Run the entrypoint funsction in the livekit agent for it to work properly

    # agents.cli.run_app(
    #     agents.assistant.AgentSession.from _scripts import res_prompt, order_prompt
    # )


