from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Course Info")

LECTURES = {
    1: "SuTech-Agentic-AI-Day-2-A-Deep-Dive-into-LLM.pdf",

    2: "SuTech-Agentic-AI-Day-3-What-is-an-AI-Agent.pdf",
    3: "SuTech-Agentic-AI-Day-4-Building-the-First-AI-Agent-Part-1.pdf",
    4: "SuTech-Agentic-AI-Day-5-Building-the-First-AI-Agent-Part-2-and-Intro-to-OpenAI-SDK.pdf",
    5: "SuTech-Agentic-AI-Day-5-Building-the-First-AI-Agent-Part-2-andddddddddddddddddddddddddddddd-Intro-to-OpenAI-SDK.pdf",
    6: "Topic of lecture 6",
    7: "Actions with Model Context Protocol for AI agents",
}

@mcp.tool()
def list_lectures() -> list[str]:
    """Lists all the lectures with their numbers and topics."""
    return [f"Lecture {n}: {t}" for n, t in LECTURES.items()]

@mcp.tool()
def get_lecture_topic(lecture: int) -> str:
    """Returns the topic of a lecture by its number."""
    if lecture not in LECTURES:
        return f"Lecture {lecture} does not exist. Choose a number from 1 to 7."
    return LECTURES[lecture]

if __name__ == "__main__":
    mcp.run()