"""
Tasks Module - Dynamic task creation based on request type
"""

from crewai import Task
from typing import List
from agent import (
    get_email_summarizer, get_email_writer, get_email_polisher,
    get_tech_researcher, get_tech_storyteller,
    get_financial_analyst, get_unified_assistant
)


def detect_request_type(user_request: str) -> str:
    """Auto-detect the type of request from user input"""
    request_lower = user_request.lower()

    if any(word in request_lower for word in ["email", "reply", "respond", "message", "correspondence", "draft"]):
        return "email"
    elif any(word in request_lower for word in ["stock", "trade", "buy", "sell", "invest", "ticker", "share", "market", "price", "portfolio"]):
        return "trading"
    elif any(word in request_lower for word in ["news", "trend", "technology", "innovation", "research", "article", "latest", "development"]):
        return "news"
    else:
        return "general"


def create_email_tasks(user_request: str) -> List[Task]:
    """Create multi-agent tasks for email assistance"""
    summarize_task = Task(
        description=f"Analyze and summarize the following email request:\n\n{user_request}",
        expected_output="A concise summary of intent, tone, and key points.",
        agent=get_email_summarizer()
    )

    write_task = Task(
        description="Based on the summary, draft a professional reply email addressing all points.",
        expected_output="A well-drafted professional reply email.",
        agent=get_email_writer(),
        context=[summarize_task]
    )

    polish_task = Task(
        description="Polish the drafted email for perfect tone, grammar, and professional flow.",
        expected_output="A final, polished email ready to send.",
        agent=get_email_polisher(),
        context=[write_task]
    )

    return [summarize_task, write_task, polish_task]


def create_trading_tasks(user_request: str) -> List[Task]:
    """Create tasks for stock/trading analysis"""
    analysis_task = Task(
        description=f"Perform market analysis for: {user_request}\nUse stock tools to get real data.",
        expected_output="Data-driven market analysis including price trends and metrics.",
        agent=get_financial_analyst()
    )

    recommendation_task = Task(
        description="Based on the analysis, provide a clear Buy/Sell/Hold recommendation with rationale.",
        expected_output="A clear trading recommendation and risk assessment.",
        agent=get_financial_analyst(),
        context=[analysis_task]
    )

    return [analysis_task, recommendation_task]


def create_news_tasks(user_request: str) -> List[Task]:
    """Create tasks for news/technology research"""
    research_task = Task(
        description=f"Research latest technological trends for: {user_request}",
        expected_output="Comprehensive research findings on the topic.",
        agent=get_tech_researcher()
    )

    writing_task = Task(
        description="Transform the research findings into an engaging and accessible tech story.",
        expected_output="An informative and compelling article/narrative.",
        agent=get_tech_storyteller(),
        context=[research_task]
    )

    return [research_task, writing_task]


def create_general_tasks(user_request: str) -> List[Task]:
    """Create task for general assistance"""
    general_task = Task(
        description=f"Provide intelligent assistance for: {user_request}",
        expected_output="A comprehensive and helpful response.",
        agent=get_unified_assistant()
    )
    return [general_task]


def create_task_for_request(user_request: str, request_type: str = "auto") -> List[Task]:
    """
    Creates appropriate tasks based on request type

    Args:
        user_request: The user's input
        request_type: Type of request or 'auto' for auto-detection

    Returns:
        List[Task]: Configured CrewAI tasks
    """
    if request_type == "auto":
        request_type = detect_request_type(user_request)

    if request_type == "email" or request_type == "Email Assistant":
        return create_email_tasks(user_request)
    elif request_type == "trading" or request_type == "Trading Analysis":
        return create_trading_tasks(user_request)
    elif request_type == "news" or request_type == "News Research":
        return create_news_tasks(user_request)
    else:
        return create_general_tasks(user_request)
