import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME = "DeepSeek Composer"
    VERSION = "1.0.0"
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
    DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "deepseek-chat")
    API_BASE_URL = os.getenv("API_BASE_URL", "https://api.deepseek.com/v1")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

settings = Settings()