import os
from dotenv import load_dotenv

load_dotenv()

from vanna import Agent, AgentConfig
from vanna.core.registry import ToolRegistry
from vanna.tools import RunSqlTool
from vanna.integrations.sqlite import SqliteRunner
from vanna.integrations.local.agent_memory import DemoAgentMemory
from vanna.integrations.google import GeminiLlmService

llm = GeminiLlmService(api_key=os.getenv("GOOGLE_API_KEY"))

runner = SqliteRunner("clinic.db")

tools = ToolRegistry()
tools.register(RunSqlTool(runner))

memory = DemoAgentMemory()

agent = Agent(
    config=AgentConfig(),
    llm=llm,
    tools=tools,
    memory=memory
)
