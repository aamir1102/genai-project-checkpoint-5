import asyncio
import base64
import pandas as pd
from IPython.display import display, HTML
from langchain_mcp_adapters.client import MultiServerMCPClient

lx_api_token_base64 = base64.b64encode(
    f"apitoken:{LEANIX_API_TOKEN}".encode()
).decode()

client = MultiServerMCPClient(
    {
        "LeanIX MCP Remote": {
            "transport": "streamable_http",
            "url": "https://sap.leanix.net/services/mcp-server/v1/mcp",
            "headers": {"Authorization": f"Basic {lx_api_token_base64}"},
        }
        # Add more servers as needed
    }
)

tools = await client.get_tools()

tool_data = [{
    'Name': tool.name,
    'Description': tool.description
} for tool in tools]

pip install langchain-classic

from langchain_classic.agents import AgentExecutor, create_react_agent, create_tool_calling_agent

from langchain_classic import hub
prompt = hub.pull("hwchase17/react")

# a. Create the Agent
agent = create_react_agent(llm=llm, tools=tools, prompt=prompt)

# b. Create the Agent Executor (The runtime that executes the loop)
agent_executor = AgentExecutor(
    agent=agent, 
    tools=tools, 
    verbose=True,
    handle_parsing_errors=True# Set to True to see the Thought/Action/Observation trace
)

question = "Can get me all the related details on application cast.ai?"
response = await agent_executor.ainvoke({"input": question})

print("\n--- Final Answer ---")
print(response["output"])

from langchain_openai import ChatOpenAI
from langchain.agents import create_tool_calling_agent
from langchain.agents.agent import AgentExecutor    # <-- correct, guaranteed
from langchain_core.prompts import ChatPromptTemplate

# Load MCP Tools
tools = await client.get_tools()

# Correct LLM for tool calling
# llm = ChatOpenAI(model="gpt-4o")

# Tool calling prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", 
     "You are an expert LeanIX assistant. Use MCP tools to retrieve fact sheet data. "
     "Prefer 'search_fact_sheet_by_name' for application queries."
    ),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}")
])

# Correct agent creation
agent = create_tool_calling_agent(llm, tools, prompt)

# Correct executor — NOT the classic one
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)

question = "Can you get me all related details on application splunk enterprise and cast.ai ?"
response = await agent_executor.ainvoke({"input": question})

print("\n--- Final Answer ---")
print(response["output"])

 