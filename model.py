
from smolagents import OpenAIServerModel
from config.settings import MODEL_ID
import os


def get_model():
    return OpenAIServerModel(
        model_id=MODEL_ID,
        api_base=os.getenv(
            "MODEL_API_BASE",
            "http://localhost:11434/v1"
        ),
        api_key="ollama",
        temperature=0.1,
        max_tokens=4096
    )
