import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

MAX_ITERATIONS = 15
MAX_FILE_SIZE = 100 * 1024
MAX_TOOL_OUTPUT = 8 * 1024