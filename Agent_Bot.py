from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END # pyright: ignore[reportMissingImports]
from dotenv import load_dotenv # pyright: ignore[reportMissingImports]
from langchain_core.messages import HumanMessage # pyright: ignore[reportMissingImports]
from langchain_openai   import ChatOpenAI # pyright: ignore[reportMissingImports]