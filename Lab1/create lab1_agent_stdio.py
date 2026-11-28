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

SERVER = str(Path(__file__).with_name("lab1_course_server.py").resolve())

async def main():
    async with MCPServerStdio(
        name="Course Info",
        params={"command": "mcp", "args": ["run", SERVER]},
    ) as course_server:
        agent = Agent(
            name="Course Assistant",
            instructions="Use the course tools to answer questions about the lectures.",
            mcp_servers=[course_server],
            model=model,
        )
        for question in ["List all the lectures", "What is lecture 7 about?"]:
            result = await Runner.run(agent, question)
            print(question)
            print(result.final_output)
            print()

asyncio.run(main())