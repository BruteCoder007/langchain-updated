from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    client = MultiServerMCPClient(
        {
            "math":{
                "command":"python",
                "args": ["mathserver.py"],
                "transport":"stdio"
            },
            "weather":{
                "url": "http://127.0.0.1:8000/mcp",
                "transport":"streamable_http"
            }
        }
    )

    import os
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    model = ChatGroq(model="qwen/qwen3.8-27b")
    tools = await client.get_tools()
    agent = create_react_agent(model,tools)

    response1 = await agent.ainvoke({"messages":[{"role":"user", "content":"what is 3 + 5 * 8"}]})
    response2 = await agent.ainvoke({"messages":[{"role":"user", "content":"what is the weather in californica"}]})

    print(f"response: {response1["messages"][-1].content}")
    print(f"response: {response2["messages"][-1].content}")

asyncio.run(main()) # to run a async function