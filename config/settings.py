
import os
from dotenv import load_dotenv

load_dotenv()

AGENT_NAME = os.getenv("AGENT_NAME", "Atlas AI")

MODEL_ID = os.getenv(
    "MODEL_ID",
    "Qwen/Qwen2.5-72B-Instruct"
)

MODEL_PROVIDER = os.getenv(
    "MODEL_PROVIDER",
    "auto"
)

MAX_STEPS = int(os.getenv("MAX_STEPS", "10"))
