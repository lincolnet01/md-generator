# core/cli_handler.py

import argparse
from utils.cli_styling import print_welcome, print_prompt, print_error, print_success, print_info
from core.persistence import load_api_keys, get_last_session

def parse_arguments():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description="markdown-gen: Generate AI project plans")
    parser.add_argument('command', nargs='?', choices=['start', 'resume', 'config', 'help'], default='menu', help="Command to run")
    return parser.parse_args()

def check_api_keys():
    """Check if API keys are configured."""
    keys = load_api_keys()
    return len(keys) > 0

def show_main_menu():
    """Display the main menu."""
    print_welcome()
    print("Welcome to markdown-gen! Create your AI Project Plan.")
    print()
    print("Available commands:")
    print("  start    - Begin a new project plan generation session.")
    print("  resume   - Load the last saved session (if available).")
    print("  config   - Manage OpenRouter API Keys.")
    print("  help     - Display help information.")
    print()
    command = input("Enter command: ").strip().lower()
    return command

def handle_config():
    """Handle API key configuration."""
    print_info("Current Keys Loaded: [N] (List placeholder/count)")  # TODO: count
    print("Options:")
    print("  add      - Add a new API key (will be stored securely).")
    print("  list     - Display current keys (masked).")
    print("  remove [index] - Remove a specific key.")
    print("  back     - Return to Main Menu.")
    while True:
        choice = input("Config> ").strip().lower()
        if choice == 'add':
            key = input("Enter OpenRouter API Key: ").strip()
            keys = load_api_keys()
            keys.append(key)
            from core.persistence import save_api_keys
            save_api_keys(keys)
            print_success("Key added successfully.")
        elif choice == 'list':
            keys = load_api_keys()
            for i, k in enumerate(keys):
                masked = k[:8] + "..." + k[-4:] if len(k) > 12 else k
                print(f"{i+1}: {masked}")
        elif choice.startswith('remove'):
            try:
                index = int(choice.split()[1]) - 1
                keys = load_api_keys()
                if 0 <= index < len(keys):
                    keys.pop(index)
                    from core.persistence import save_api_keys
                    save_api_keys(keys)
                    print_success("Key removed.")
                else:
                    print_error("Invalid index.")
            except:
                print_error("Usage: remove [index]")
        elif choice == 'back':
            break
        else:
            print_error("Invalid choice.")

def handle_resume():
    """Handle resuming last session."""
    session = get_last_session()
    if session:
        print_info(f"Resuming session: {session['project_title']}")
        return session
    else:
        print_error("No active session found.")
        return None