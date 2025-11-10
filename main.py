from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from typing import Annotated, TypedDict
from os import getenv
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# --- LangGraph Setup ---
llm = ChatOpenAI(
    api_key=getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    model="minimax/minimax-m2:free",
)

# Working with tools
from langchain_community.utilities import ArxivAPIWrapper, WikipediaAPIWrapper
from langchain_community.tools import ArxivQueryRun, WikipediaQueryRun

## Arxiv And Wikipedia tools
arxiv_wrapper = ArxivAPIWrapper(top_k_results=1, doc_content_chars_max=300)
arxiv_tool = ArxivQueryRun(api_wrapper=arxiv_wrapper)

api_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=300)
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)

tools = [arxiv_tool, wiki_tool]

# Langgraph Application with tools
class State(TypedDict):
    messages: Annotated[list, add_messages]

graph_builder = StateGraph(State)

llm_with_tools = llm.bind_tools(tools)

def chatbot(state: State):
    return {"messages": [llm_with_tools.invoke(state['messages'])]}

from langgraph.prebuilt import ToolNode, tools_condition
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
tool_node = ToolNode(tools=tools)
graph_builder.add_node("tools", tool_node)

graph_builder.add_conditional_edges(
    "chatbot",
    tools_condition)
graph_builder.add_edge("tools", "chatbot")
graph_builder.add_edge("chatbot", END)
graph = graph_builder.compile()

user_input = "Hi there! Can you tell me about the latest research on quantum computing?"

from langchain_core.messages import AIMessage, HumanMessage
  # or your actual message schema import

events = graph.stream(
    {"messages": [("user", user_input)]}, stream_mode="values"
)
for event in events:
    last_message = event["messages"][-1]
    # Use isinstance() to filter only AI messages
    if isinstance(last_message, AIMessage):
        print(last_message.content)