import asyncio
import os
from pathlib import Path

from openai import AsyncOpenAI
from agents import Agent, Runner, OpenAIChatCompletionsModel, set_tracing_disabled
from agents.mcp import MCPServerStdio
from dotenv import load_dotenv

load_dotenv()
set_tracing_disabled(True)

client = AsyncOpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
)
model = OpenAIChatCompletionsModel(model="qwen/qwen3.8-27b", openai_client=client)

BASE = Path(__file__).parent.resolve()
COURSE_SERVER = str(BASE.parent / "Lab1" / "lab1_course_server.py")
NOTES_DIR = str(BASE / "notes")


async def main():
    async with MCPServerStdio(
        name="Course Info",
        params={"command": "mcp", "args": ["run", COURSE_SERVER]},
    ) as course_server, MCPServerStdio(
        name="Filesystem",
        params={
            "command": "npx",
            "args": ["-y", "@modelcontextprotocol/server-filesystem", NOTES_DIR],
        },
        client_session_timeout_seconds=60,
    ) as fs_server:

        agent = Agent(
            name="Hybrid Agent",
            instructions=(
                "You have course tools and filesystem tools. "
                "Use the course tools to get lecture information and "
                "the filesystem tools to create and list files in the notes folder."
            ),
            mcp_servers=[course_server, fs_server],
            model=model,
        )

        r1 = await Runner.run(
            agent,
            f"Get all the lectures, then create the file {NOTES_DIR}/revision_list.md "
            "listing all lectures, one per line.",
        )
        print(r1.final_output)

        r2 = await Runner.run(agent, f"List the files in {NOTES_DIR}")
        print(r2.final_output)


if __name__ == "__main__":
    asyncio.run(main())