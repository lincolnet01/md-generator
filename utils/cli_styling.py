# utils/cli_styling.py

# ANSI escape codes for styling
RESET = "\033[0m"
BOLD = "\033[1m"

# Colors
CYAN = "\033[36m"      # Primary Prompt
WHITE = "\033[37m"     # AI Response Content
YELLOW = "\033[33m"    # System Information
GREEN = "\033[32m"     # Success/Confirmation
RED = "\033[31m"       # Error/Failure
GREY = "\033[90m"      # Section Dividers

def primary_prompt(text):
    return f"{CYAN}{text}{RESET}"

def ai_response(text):
    return f"{WHITE}{text}{RESET}"

def system_info(text):
    return f"{YELLOW}{text}{RESET}"

def success(text):
    return f"{GREEN}{text}{RESET}"

def error(text):
    return f"{RED}{text}{RESET}"

def divider(text=""):
    return f"{GREY}{text}{RESET}"

def bold(text):
    return f"{BOLD}{text}{RESET}"

def print_welcome():
    print(f"{BOLD}{CYAN}======================================= {RESET}")
    print(f"{BOLD}{CYAN}|          markdown-gen Initializing       | {RESET}")
    print(f"{BOLD}{CYAN}======================================= {RESET}")
    print()

def print_prompt(text):
    print(f"{CYAN}[Input Required]{RESET} {text}")

def print_ai_waiting():
    print(f"{GREY}... Contacting meta-llama/llama-3.2-3b-instruct:free via OpenRouter ...{RESET}")

def print_error(text):
    print(f"{BOLD}{RED}[ERROR]{RESET} {text}")

def print_success(text):
    print(f"{GREEN}[SUCCESS]{RESET} {text}")

def print_info(text):
    print(f"{YELLOW}[INFO]{RESET} {text}")