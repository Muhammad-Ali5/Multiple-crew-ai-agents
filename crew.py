"""
Crew Module - Manages the CrewAI execution
"""

from crewai import Crew
from tasks import create_task_for_request


def create_crew(user_request: str, request_type: str = "auto") -> Crew:
    """
    Creates a crew with specialized agents and multiple tasks
    
    Args:
        user_request: User's input/question
        request_type: Type of request ('email', 'news', 'trading', 'auto')
    
    Returns:
        Crew: Configured CrewAI crew
    """
    tasks = create_task_for_request(user_request, request_type)
    
    # Extract unique agents from tasks
    agents = []
    for task in tasks:
        if task.agent not in agents:
            agents.append(task.agent)
    
    crew = Crew(
        agents=agents,
        tasks=tasks,
        verbose=True,  # Set to True for multi-agent feedback
        process="sequential",
        memory=False,
        cache=True
    )
    
    return crew


def run_crew(user_request: str, request_type: str = "auto"):
    """
    Execute the crew and return results
    
    Args:
        user_request: User's input
        request_type: Type of request
    
    Returns:
        str: Assistant's response
    """
    crew = create_crew(user_request, request_type)
    result = crew.kickoff()
    return result.raw if hasattr(result, 'raw') else str(result)
