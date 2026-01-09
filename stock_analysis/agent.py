import os
import yaml
from typing import Annotated
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools import transfer_to_agent, ToolContext
from mcp_yahoo_finance.server import YahooFinance


# Load environment variables
load_dotenv()

# Load configuration
config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.yaml")
with open(config_path, "r") as f:
    config = yaml.safe_load(f)

provider = config.get("provider", "google")
model_name = config.get("models", {}).get(provider, "gemini-2.0-flash-exp")

# Initialize YahooFinance
yf_lib = YahooFinance()

# --- TOOL DEFINITIONS ---

def get_stock_price(symbol: str) -> str:
    """Get the current price for a stock ticker.
    
    Args:
        symbol: The ticker symbol (e.g. AAPL).
    """
    try:
        price = yf_lib.get_current_stock_price(symbol=symbol)
        return str(price)
    except Exception as e:
        return f"Error: {e}"

def get_news(symbol: str) -> str:
    """Get the latest news for a stock ticker.
    
    Args:
        symbol: The ticker symbol.
    """
    try:
        news = yf_lib.get_news(symbol=symbol)
        return str(news)
    except Exception as e:
        return f"Error: {e}"

def get_recommendations(symbol: str) -> str:
    """Get analyst recommendations for a stock ticker.
    
    Args:
        symbol: The ticker symbol.
    """
    try:
        recs = yf_lib.get_recommendations(symbol=symbol)
        return str(recs)
    except Exception as e:
        return f"Error: {e}"

# --- AGENT DEFINITIONS ---

# Helper tool to transfer to buyer
def transfer_to_buyer_agent(tool_context: ToolContext):
    """Transfer the user to the buyer_agent for stock replacement recommendations."""
    transfer_to_agent("buyer_agent", tool_context)

# 1. Buyer Agent (Strategist)
buyer_agent = Agent(
    name="buyer_agent",
    model=model_name,
    description="Investment Strategist focused on recommending replacement stocks.",
    instruction="""
    You are an Investment Strategist. 
    Your goal is to recommend high-quality replacement stocks when the user is selling another stock.
    Use the available tools to verify the price and news of any stock you recommend.
    Always explain why your recommendation is a better alternative.
    """,
    tools=[get_stock_price, get_news, get_recommendations]
)

# 2. Seller Agent (Analyst) - Main Entry Point
seller_agent = Agent(
    name="seller_agent",
    model=model_name,
    description="Senior Financial Analyst that analyzes stocks and coordinates replacement if needed.",
    sub_agents=[buyer_agent],
    instruction="""
    You are a Senior Financial Analyst. 
    Your workflow:
    1. Analyze the requested stock using the tools (price, news, recommendations).
    2. Provide a clear analysis and a decision: SELL, HOLD, or BUY.
    3. If the decision is SELL, immediately transfer the user to the `buyer_agent` 
       to find a suitable replacement. Do NOT try to recommend a replacement yourself; 
       the buyer_agent is the specialist for that.
    
    Be objective and data-driven.
    """,
    tools=[
        get_stock_price, 
        get_news, 
        get_recommendations,
        transfer_to_buyer_agent
    ]
)

# Required by ADK loader
root_agent = seller_agent
