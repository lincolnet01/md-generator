# config/settings.py

# Default OpenRouter model
DEFAULT_MODEL = "meta-llama/llama-3.2-3b-instruct:free"

# Maximum number of API keys for rotation
MAX_API_KEYS = 5

# Default file paths
API_KEYS_FILE = "data/api_keys.json"
SESSION_HISTORY_DIR = "data/session_history/"

# Base URL for OpenRouter API
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1/chat/completions"

# Retry settings
MAX_RETRIES = 3
RETRY_DELAY = 5  # seconds

# Placeholder for API key - USER MUST REPLACE THIS WITH THEIR ACTUAL KEY
OPENROUTER_API_KEY_PLACEHOLDER = "YOUR_OPENROUTER_API_KEY_HERE"