# main.py

import asyncio
from core.cli_handler import check_api_keys, show_main_menu, handle_config, handle_resume
from core.plan_generator import run_plan_generation
from utils.cli_styling import print_error

def main():
    """Main entry point."""
    if not check_api_keys():
        print_error("No API keys configured. Please run 'config' first.")
        handle_config()
        return
    
    while True:
        command = show_main_menu()
        if command == 'start':
            asyncio.run(run_plan_generation())
        elif command == 'resume':
            session = handle_resume()
            if session:
                asyncio.run(run_plan_generation(session))
        elif command == 'config':
            handle_config()
        elif command == 'help':
            print("Help: Use commands start, resume, config, help.")
        elif command in ['exit', 'quit']:
            break
        else:
            print_error("Invalid command.")

if __name__ == "__main__":
    main()