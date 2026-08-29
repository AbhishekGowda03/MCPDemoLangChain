from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
import os
load_dotenv()

import asyncio
import sys

async def main():
    client = MultiServerMCPClient(
        {
            "math":{
                "command":sys.executable,
                "args":["mathserver.py"],
                "transport":"stdio"
            },
            "weather":{
                "url":"http://localhost:8000/mcp",
                "transport":"streamable-http"
            }
        }
    )


    import os
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    tools= await client.get_tools()
    model = ChatGroq(model="qwen/qwen3.6-27b")

    agent = create_agent(model, tools)

    math_responce = await agent.ainvoke({"messages":[{"role":"user","content":"What is 5 + 300?"}]})
    print("Math Response:", math_responce["messages"][-1].content)

    weather_responce = await agent.ainvoke({"messages":[{"role":"user","content":"What is the weather in New York?"}]})
    print("Weather Response:", weather_responce["messages"][-1].content)

asyncio.run(main())