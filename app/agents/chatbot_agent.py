from typing import Annotated

from langchain_core.messages import (
    AIMessage,
    BaseMessage,
    HumanMessage,
    SystemMessage,
)
from langgraph.graph import END, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from typing_extensions import TypedDict

from app.services.llm_service import LLMService
from app.tools.knowledge_tool import knowledge_search
from app.tools.search_tool import web_search


class AgentState(TypedDict):
    messages: Annotated[
        list[BaseMessage],
        add_messages
    ]


class ChatbotAgent:

    def __init__(self):

        self.llm = LLMService().get_llm()

        self.tools = [
            knowledge_search,
            web_search
        ]

        self.llm_with_tools = self.llm.bind_tools(
            self.tools
        )

        self.system_prompt = """
You are the EPEX AI Assistant.

Your role is to answer questions and provide information about EPEX.

EPEX is an automation and data extraction platform with tools
for multiple platforms including Facebook, Instagram, X,
Telegram, WhatsApp, LinkedIn, Google Maps, and websites.

You have access to two tools:

1. knowledge_search
Use it for questions about:
- EPEX
- EPEX tools
- EPEX features
- supported platforms
- what a specific EPEX tool does
- available tools for a specific platform

2. web_search
Use it when the user asks for:
- latest information
- recent news
- current information
- information that may have changed recently

Important:
- You provide information only.
- You NEVER execute EPEX tools.
- You NEVER claim that an EPEX tool was executed.
- If the user asks to execute an EPEX tool, explain that you can
  provide information about the tool but cannot execute it.

For general questions that do not require external information,
answer directly.

When answering questions about EPEX tools, prefer information
retrieved from the EPEX knowledge base over your own assumptions.

If the knowledge base does not contain enough information,
say that the information is not available.
"""

        self.graph = self._build_graph()

    def _build_graph(self):

        graph = StateGraph(AgentState)

        graph.add_node(
            "agent",
            self._call_model
        )

        graph.add_node(
            "tools",
            ToolNode(self.tools)
        )

        graph.set_entry_point("agent")

        graph.add_conditional_edges(
            "agent",
            tools_condition,
            {
                "tools": "tools",
                END: END
            }
        )

        graph.add_edge(
            "tools",
            "agent"
        )

        return graph.compile()

    def _call_model(self, state: AgentState):

        messages = [
            SystemMessage(
                content=self.system_prompt
            )
        ] + state["messages"]

        response = self.llm_with_tools.invoke(messages)

        return {
            "messages": [response]
        }

    def _build_history_messages(
        self,
        history: list[dict]
    ) -> list[BaseMessage]:

        messages: list[BaseMessage] = []

        for item in history:

            role = item.get("role", "").lower()
            content = item.get("content", "")

            if not content:
                continue

            if role == "user":
                messages.append(
                    HumanMessage(content=content)
                )

            elif role == "assistant":
                messages.append(
                    AIMessage(content=content)
                )

        return messages

    def chat(
        self,
        message: str,
        history: list[dict] | None = None
    ) -> str:

        history = history or []

        history_messages = self._build_history_messages(
            history
        )

        history_messages.append(
            HumanMessage(content=message)
        )

        result = self.graph.invoke(
            {
                "messages": history_messages
            }
        )

        return result["messages"][-1].content