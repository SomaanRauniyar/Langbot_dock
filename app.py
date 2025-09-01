# Import necessary modules and setup for FastAPI, LangGraph, and LangChain
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")
tavily_api_key = os.getenv("TAVILY_API_KEY")

# Predefined list of supported model names
MODEL_NAMES = [
    "llama-3.1-8b-instant",
    "llama-3.3-70b-versatile",
]

# Initialize tools (Tavily Search here, can add more later)
tools = [TavilySearchResults(max_results=2)]

# FastAPI application setup
app = FastAPI(title="LangGraph AI Agent")

# Define the request schema
class RequestState(BaseModel):
    model_name: str
    system_prompt: str
    messages: List[str]

# Chat endpoint
@app.post("/chat")
def chat_endpoint(request: RequestState):
    """
    API endpoint to interact with the chatbot using LangGraph and tools.
    Dynamically selects the model specified in the request.
    """
    try:
        # Validate model
        if request.model_name not in MODEL_NAMES:
            return JSONResponse(
                status_code=400,
                content={"error": "Invalid model name. Please select a valid model."},
            )

        # Initialize the LLM with the selected model
        llm = ChatGroq(groq_api_key=groq_api_key, model_name=request.model_name)

        # Create a ReAct agent
        agent = create_react_agent(llm, tools=tools)

        # Format messages properly
        formatted_messages = [{"role": "system", "content": request.system_prompt}]
        formatted_messages.extend(
            [{"role": "user", "content": msg} for msg in request.messages]
        )
        state = {"messages": formatted_messages}

        # Run the agent
        result = agent.invoke(state)

        # Normalize response into a consistent format
        if isinstance(result, dict) and "messages" in result:
            return result
        else:
            return {
                "messages": [{"type": "ai", "content": str(result)}]
            }

    except Exception as e:
        return JSONResponse(
            status_code=500, content={"error": f"Internal server error: {str(e)}"}
        )

# Run the application
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
