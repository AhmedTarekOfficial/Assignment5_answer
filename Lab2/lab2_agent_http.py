import asyncio
import os

from openai import AsyncOpenAI
from agents import Agent, Runner, OpenAIChatCompletionsModel, set_tracing_disabled
from agents.mcp import MCPServerStreamableHttp
from dotenv import load_dotenv

load_dotenv()
set_tracing_disabled(True)

client = AsyncOpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
)
model = OpenAIChatCompletionsModel(model="qwen/qwen3.8-27b", openai_client=client)

URL = "http://localhost:8000/mcp"


async def run_agent(name, question):
    async with MCPServerStreamableHttp(
        name="Course Info",
        params={"url": URL},
    ) as server:
        tools = await server.list_tools()
        print(f"{name} discovered tools: {[t.name for t in tools]}")

        agent = Agent(
            name=name,
            instructions="Use the course tools to answer questions about the lectures.",
            mcp_servers=[server],
            model=model,
        )
        result = await Runner.run(agent, question)
        print(f"{name} answer: {result.final_output}\n")


async def main():
    await asyncio.gather(
        run_agent("Agent A", "What is lecture 3 about?"),
        run_agent("Agent B", "What is lecture 7 about?"),
    )


if __name__ == "__main__":
    asyncio.run(main())