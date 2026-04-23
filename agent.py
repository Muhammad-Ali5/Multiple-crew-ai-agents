"""
Agent Module - Defines the unified AI assistant agent
"""

from crewai import Agent, LLM
from tools import get_stock_price, get_web_search_tool
from dotenv import load_dotenv

load_dotenv()

def get_llm(temperature=0.7):
    """Get standardized LLM instance with model from environment"""
    import os
    model_name = os.getenv("MODEL_NAME", "gemini/gemini-2.0-flash")
    return LLM(
        model=model_name,
        temperature=temperature,
    )

# --- EMAIL AGENTS ---
def get_email_summarizer():
    return Agent(
        llm=get_llm(0.3),
        role="Email Summary Agent",
        goal="Extract intent, tone, and key action items from emails clearly and concisely.",
        backstory="Expert in email communication analysis with a focus on precision and clarity.",
        verbose=False,
        allow_delegation=False
    )

def get_email_writer():
    return Agent(
        llm=get_llm(0.7),
        role="Reply Email Agent",
        goal="Generate professional and respectful reply emails addressing all requirements.",
        backstory="Skilled in professional communication and etiquette, capable of drafting effective responses.",
        verbose=False,
        allow_delegation=False
    )

def get_email_polisher():
    return Agent(
        llm=get_llm(0.5),
        role="Email Polishing Agent",
        goal="Refine the final reply to ensure perfect grammar, tone, and clarity.",
        backstory="Meticulous editor with an eye for professional polish and natural flow.",
        verbose=False,
        allow_delegation=False
    )

# --- NEWS AGENTS ---
def get_tech_researcher():
    from tools import get_web_search_tool, analyze_sentiment
    return Agent(
        llm=get_llm(0.4),
        role="Senior Technology Researcher",
        goal="Discover and analyze groundbreaking technological trends in {topic}.",
        backstory="Visionary researcher at the forefront of innovation, specialized in emerging tech analysis.",
        tools=[get_web_search_tool(), analyze_sentiment],
        verbose=False,
        allow_delegation=True
    )

def get_tech_storyteller():
    return Agent(
        llm=get_llm(0.7),
        role="Technology Storyteller",
        goal="Transform complex innovations into engaging and accessible narratives.",
        backstory="Talented communicator who makes high-tech concepts understandable for everyone.",
        verbose=False,
        allow_delegation=False
    )

# --- FINANCE AGENTS ---
def get_financial_analyst():
    from tools import get_stock_price, get_historical_stock_data
    return Agent(
        llm=get_llm(0.2),
        role="Financial Analysis Expert",
        goal="Provide data-driven stock analysis and clear trading recommendations.",
        backstory="Expert in market indicators and technical analysis with a focus on objectivity.",
        tools=[get_stock_price, get_historical_stock_data],
        verbose=False,
        allow_delegation=False
    )

def get_unified_assistant():
    """Legacy support for a general agent if needed"""
    return Agent(
        llm=get_llm(),
        role="General AI Assistant",
        goal="Provide versatile assistance across various tasks.",
        backstory="A broad-knowledge assistant designed for general inquiries.",
        verbose=False
    )
