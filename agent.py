
from smolagents import ToolCallingAgent

from model import get_model
from tools.web_search import web_search
from config.settings import MAX_STEPS


def create_agent():
    model = get_model()

    agent = ToolCallingAgent(
        model=model,
        tools=[web_search],
        max_steps=MAX_STEPS,
        verbosity_level=2,
        name="atlas_research_agent",
        description=(
            "An autonomous research agent that "
            "searches the internet and analyzes "
            "information to answer research questions."
        )
    )

    return agent
