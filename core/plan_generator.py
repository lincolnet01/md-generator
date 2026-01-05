# core/plan_generator.py

import asyncio
from config.default_prompts import SYSTEM_PROMPT, CATEGORY_PROMPTS, FINAL_PROMPT
from core.ai_interaction import generate_response
from core.persistence import create_session, update_session, add_conversation_turn, load_session
from utils.cli_styling import print_prompt, print_ai_waiting, print_error, print_success, print_info, ai_response, divider

CATEGORIES = [
    "Data Sources",
    "Security Needs", 
    "Performance Benchmarks",
    "Libraries/Frameworks",
    "Tech Stack"
]

async def start_new_session():
    """Start a new planning session."""
    print_prompt("Enter the project name:")
    project_name = input("> ").strip()
    if not project_name:
        print_error("Project name cannot be empty.")
        return None
    
    print_prompt("Describe the AI application you intend to build (e.g., \"A tool to automatically generate Python unit tests for Flask apps\"):")
    initial_description = input("> ").strip()
    if not initial_description:
        print_error("Description cannot be empty.")
        return None
    
    session = create_session(project_name, initial_description)
    # Add initial description as first turn
    add_conversation_turn(session['session_id'], 'USER', f"Project: {project_name}\nDescription: {initial_description}")
    session = load_session(session['session_id'])  # Reload to get updated
    return session

async def run_conversation_loop(session):
    """Run the iterative conversation loop."""
    session_id = session['session_id']
    conversation = session['conversation_turns']
    
    current_category_index = 0
    key_index = 0
    
    while current_category_index < len(CATEGORIES):
        category = CATEGORIES[current_category_index]
        
        # Prepare prompt for this category
        category_prompt = f"{SYSTEM_PROMPT}\n\nCurrently focusing on: {category}\n{CATEGORY_PROMPTS[category]}"
        
        print_ai_waiting()
        try:
            ai_question, key_index = await generate_response(category_prompt, conversation, key_index)
        except Exception as e:
            print_error(f"Failed to get AI response: {e}")
            return False
        
        print()
        print(ai_response(ai_question))
        print()
        
        # Add AI turn to conversation
        conversation = add_conversation_turn(session_id, 'AI', ai_question)['conversation_turns']
        
        while True:
            user_input = input("> ").strip()
            if user_input.lower() == 'suggest':
                # Get AI suggestion
                suggest_prompt = f"Provide a comprehensive suggestion for the '{category}' category based on the project: {session['initial_prompt']} and previous responses."
                print_ai_waiting()
                try:
                    suggestion, key_index = await generate_response(suggest_prompt, conversation, key_index)
                except Exception as e:
                    print_error(f"Failed to get suggestion: {e}")
                    continue
                
                print("AI Suggestion:")
                print(ai_response(suggestion))
                print()
                print_prompt("Accept this suggestion? (y/n or modify):")
                confirm = input("> ").strip().lower()
                if confirm == 'y':
                    user_input = suggestion
                elif confirm.startswith('n'):
                    continue
                else:
                    user_input = confirm  # Modified version
            
            if user_input:
                break
        
        # Add user turn
        conversation = add_conversation_turn(session_id, 'USER', user_input)['conversation_turns']
        
        # Check if we can proceed to next category
        # For simplicity, assume user provides enough info, proceed after one answer
        # In real implementation, AI could decide
        current_category_index += 1
        print(divider("--- Next Category ---"))
    
    return True

async def finalize_plan(session):
    """Generate the final markdown plan."""
    session_id = session['session_id']
    conversation = session['conversation_turns']

    # Build a comprehensive prompt with conversation history
    conversation_text = "\n".join([f"{turn['speaker']}: {turn['content']}" for turn in conversation])
    full_prompt = f"{FINAL_PROMPT}\n\nFull Conversation History:\n{conversation_text}"

    print_ai_waiting()
    final_content, _ = await generate_response(full_prompt, [])  # Empty conversation since it's included in prompt

    # Create markdown folder if not exists
    import os
    os.makedirs("markdown", exist_ok=True)

    # Filename: project_name_timestamp.md
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    project_name = session['project_title'].replace(" ", "_").lower()
    filename = f"markdown/{project_name}_{timestamp}.md"
    with open(filename, 'w') as f:
        f.write(final_content)

    update_session(session_id, {'status': 'COMPLETED', 'final_output_path': filename})

    print_success(f"Plan generated successfully: {filename}")
    print("You can now paste this into your coding agent.")

async def run_plan_generation(session=None):
    """Main plan generation flow."""
    if not session:
        session = await start_new_session()
        if not session:
            return
    
    success = await run_conversation_loop(session)
    if success:
        await finalize_plan(session)