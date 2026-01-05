# markdown-gen

## Project Description
I want to create an app that help me create a plan for my AI coding project or vibe code. The app should allow me to describe the application I want to build and use AI to ask the follow up questions about all the requirement for the AI to successfully understand and build the app. It should be CLI application and I want to use openrouter free model for the AI part. 

## Product Requirements Document
Product Requirements Document (PRD) for markdown-gen

1. Introduction
1.1. Project Goal
The goal of markdown-gen is to provide a command-line interface (CLI) tool that assists users in generating a comprehensive, structured plan for an AI coding project, often referred to as a \"vibe code\" or initial project concept. The tool will use an AI backend (via OpenRouter) to interview the user based on their initial description and refine the requirements into a detailed, actionable Markdown document suitable for pasting into AI coding agents (e.g., OpenCode, Claude Code).

1.2. Scope
This document details the functional and non-functional requirements for markdown-gen, focusing on the CLI interface, AI interaction logic, persistence, and security related to API key management.

2. Goals and Success Metrics
2.1. Primary Goal
To generate a high-quality Markdown plan document for an AI coding project based on a short initial user prompt.

2.2. Success Metrics
*   Successful generation of a complete Markdown document within 5 iterations of AI questioning.
*   Robust handling of OpenRouter API errors without crashing.
*   User ability to resume an interrupted session successfully.
*   User satisfaction with the structure and depth of the generated plan.

3. User Stories
3.1. As a developer, I want to launch the application easily from the terminal so that I can quickly start drafting my project plan.
3.2. As a developer, I want to input a brief idea for an AI application, so the tool can guide me through detailing the requirements.
3.3. As a developer, I want the AI to ask intelligent, structured follow-up questions covering all necessary aspects (data, security, performance) of the project.
3.4. As a developer, I want to provide answers either by typing them manually or accepting an AI-generated suggestion for speed.
3.5. As a developer, I want the final output to be a clean Markdown file that I can easily copy and paste into an AI coding assistant.
3.6. As a developer, I want the application to save my current progress so I can resume planning later if I need to stop unexpectedly.
3.7. As a developer managing API keys, I want to securely configure multiple OpenRouter keys so that the application can automatically handle rate limits without user intervention.

4. Functional Requirements

4.1. CLI Interface (FR1)
FR1.1: The application must be executable via the command: python3 markdown-gen.py.
FR1.2: The CLI must provide clear instructions upon launch or if required arguments are missing.
FR1.3: The CLI output must be styled (e.g., using colors or formatting) for readability.

4.2. AI Interaction and Generation (FR2)
FR2.1: Initial Input: The user provides a high-level description of the desired AI application when launching the CLI.
FR2.2: Question Set: The AI engine must follow a fixed, structured questionnaire flow designed to elicit requirements in key categories:
    *   Data Sources/Inputs/Outputs
    *   Security Needs (Data handling, access control)
    *   Performance Benchmarks (Latency, throughput expectations)
    *   Specific Libraries/Frameworks (Target stack for the resulting project)
    *   Technical Stack Confirmation (If applicable to the target project).
FR2.3: Iterative Refinement: The AI must be able to ask clarifying or refining questions based on previous user responses.
FR2.4: User Response Modes: For each AI question, the user must have two options:
    a) Type a manual answer.
    b) Type a command (e.g., \/suggest) to receive an AI-generated suggestion for the answer, which the user can then accept or modify.
FR2.5: Output Format: The final output must strictly be a single Markdown file (.md) containing the complete project plan.

4.3. AI Model Specification (FR3)
FR3.1: The application must exclusively use the OpenRouter API.
FR3.2: The default model configuration must target a free tier model, specifically: deepseek-r1-0528:free.

4.4. Persistence and State Management (FR4)
FR4.1: Conversation History: The application must persist the conversation history (user inputs and AI prompts/responses) between sessions.
FR4.2: Partially Completed Plans: If the process is interrupted, the last known state of the evolving Markdown plan must be savable and restorable upon restarting the CLI.
FR4.3: Storage Mechanism: Local JSON files are the preferred mechanism for persistence, easily accessible to the Python CLI application.

4.5. Error Handling and Resilience (FR5)
FR5.1: Network Failures: The application must detect general network connectivity failures and notify the user clearly.
FR5.2: API Failure Handling: The application must detect specific OpenRouter API errors (e.g., 429 Rate Limit, 5xx Server Errors).
FR5.3: Retry Mechanism: Upon detecting recoverable errors (like transient network issues or initial rate limits), the application should notify the user and attempt a small number of automatic retries before failing the current step.

5. Non-Functional Requirements

5.1. Security and API Key Management (NFR1)
NFR1.1: API Keys Storage: OpenRouter API keys must never be hardcoded in the source repository.
NFR1.2: Secure Input: Keys must be provided by the user at runtime (e.g., via environment variables or a secure configuration prompt on first run).
NFR1.3: Key Rotation/Fallback: The system must support storing and rotating up to five (5) distinct OpenRouter API keys.
NFR1.4: Automatic Rotation Strategy: When a rate limit or quota exhaustion error (e.g., HTTP 429) is detected for the currently active key, the application must automatically fall back to the next available key in the rotation sequence.
NFR1.5: Key Management Interface: Users must have an option within the CLI setup or configuration file to add, remove, or update stored keys.

5.2. Performance (NFR2)
NFR2.1: Latency: The time taken for the AI to generate a response (excluding user typing time) should ideally be under 15 seconds, acknowledging dependence on the specific OpenRouter model chosen.

5.3. Maintainability (NFR3)
NFR3.1: Codebase: The application must be implemented in Python, adhering to standard Python conventions.

6. Technical Specifications
6.1. Technology Stack (Target Project Requirements - Metadata)
*   Primary Language: Python (for the CLI application itself).
*   AI Interaction Layer: Python library capable of handling HTTP requests and JSON manipulation (e.g., `requests` or `httpx`).
*   CLI Styling: A library such as `Rich` or `Click` should be utilized for presentation.

6.2. AI Prompt Engineering Strategy
The system prompt sent to the AI must firmly establish its role: \"You are an expert requirements analyst drafting a foundational plan for an AI coding agent. Based on the user's initial description, ask structured questions focusing on Data Sources, Security, Performance, and Tech Stack. Format your response clearly, listing the next question(s) to the user.\"

7. Acceptance Criteria
AC1: Executing python3 markdown-gen.py successfully launches the interactive session.
AC2: After 3-5 rounds of interaction, a complete Markdown file named based on the project concept is generated in the current directory.
AC3: If the user terminates the process abruptly (Ctrl+C) and restarts the CLI, the application prompts the user to resume the partially completed plan.
AC4: If the configured API keys are exhausted or invalid, the system attempts to switch keys if available, otherwise, it exits gracefully with an informative error message.

## Technology Stack
# Technology Stack for markdown-gen

This document outlines the recommended technology stack for the `markdown-gen` CLI application. The chosen technologies prioritize ease of development, robust CLI interaction, reliable AI integration via OpenRouter, and necessary persistence and error handling for production use.

## Core Application Language and Frameworks

| Component | Technology | Justification |
| :--- | :--- | :--- |
| **Programming Language** | Python 3.10+ | Chosen for its extensive ecosystem, readability, and strong support for CLI tools and API integrations. |
| **CLI Interface** | `Typer` (or `Click`) | Provides a modern, highly productive way to build complex CLI applications with excellent automatic documentation generation and clear structure. (Typer is preferred for simplicity and reliance on type hints). |
| **CLI Styling/UX** | `Rich` | Essential for producing a high-quality, styled terminal output, including tables, progress bars, and attractive error messages, fulfilling the styling expectation. |
| **HTTP Client** | `httpx` | A modern, fully asynchronous HTTP client. Crucial for handling potentially long-running AI requests efficiently without blocking the main thread, supporting the asynchronous nature needed for retries/rate limiting. |

## AI Integration and Configuration

| Component | Technology | Justification |
| :--- | :--- | :--- |
| **AI Provider** | OpenRouter | Specified requirement to leverage their free model tier. |
| **AI Model** | `deepseek-r1-0528:free` | Specified free model target for initial development and usage within the free tier constraints. |
| **API Key Management** | Environment Variables / Configuration File | API keys must *never* be hardcoded. Stored securely as environment variables, with a configuration file mechanism allowing the user to define and rotate keys. |
| **Key Rotation Strategy** | Custom Implementation (Round-Robin/Fallback) | Implementation logic using `httpx` request failure detection (HTTP 429/5xx) to cycle through the list of up to 5 configured keys. |

## Data Handling and Persistence

| Component | Technology | Justification |
| :--- | :--- | :--- |
| **Configuration Storage** | JSON or YAML File (`.config` directory) | Used for storing user settings, the list of rotated API keys, and application preferences. Simple to read/write in Python. |
| **Session/Conversation Persistence** | JSON File (Per Session) | Required to persist partially completed plans and conversation history. JSON is suitable for structured conversational data that needs to be reloaded to resume work after an interruption. |
| **Data Handling Library** | Built-in `json` module | Sufficient for serialization and deserialization of the required structured data. |

## Error Handling and Resilience

| Component | Technology | Justification |
| :--- | :--- | :--- |
| **Asynchronous Handling** | `asyncio` | Necessary foundation for implementing non-blocking network requests, essential for effective rate-limit monitoring and automatic retries without freezing the CLI experience. |
| **Retry Mechanism** | Custom implementation leveraging `asyncio` and `httpx` | Implementing exponential backoff logic combined with API error detection (rate limit errors, network failures) to gracefully retry requests before failing entirely. |
| **Error Reporting** | `Rich` | Used to present clear, stylized, non-crashing error messages to the user regarding API failures, network issues, or configuration problems. |

## Development and Tooling

| Component | Technology | Justification |
| :--- | :--- | :--- |
| **Code Formatting** | `Black` | Ensures consistent, opinionated code formatting across the entire project. |
| **Linting/Static Analysis** | `Ruff` (or `Flake8`) | Catches potential bugs, enforces coding standards, and improves overall code quality before execution. |
| **Dependency Management** | `Poetry` (or `pip-tools`) | Provides robust management of project dependencies, locking versions for reproducible builds. |

## Project Structure
# Project Structure Document: markdown-gen

## 1. Overview

This document details the file and directory structure for the `markdown-gen` CLI application. `markdown-gen` is a Python application designed to guide users through the process of defining an AI coding project by interacting with an OpenRouter-hosted free AI model (like `deepseek-r1-0528:free`) to generate a comprehensive project plan in Markdown format.

## 2. Directory Structure

```
markdown-gen/
├── .env                    # Stores environment variables, primarily API keys (for security).
├── README.md               # Project documentation overview.
├── requirements.txt        # Python package dependencies.
├── main.py                 # Entry point for the CLI application.
├── core/                   # Core logic modules.
│   ├── __init__.py
│   ├── cli_handler.py      # Handles command-line argument parsing and initialization.
│   ├── ai_interaction.py   # Manages communication with the OpenRouter API.
│   ├── plan_generator.py   # Orchestrates the conversation flow and requirement gathering.
│   └── persistence.py      # Handles local data storage (history, settings).
├── config/                 # Configuration files and default settings.
│   ├── __init__.py
│   ├── settings.py         # Stores application constants and default model choices.
│   └── default_prompts.py  # Stores initial system prompts and fixed question sets.
├── data/                   # Directory for persistent local data storage.
│   ├── session_history/    # Stores ongoing or completed plan conversation logs (JSON).
│   └── api_keys.json       # Secure storage for rotated OpenRouter API keys (encrypted or securely managed).
└── utils/                  # Helper functions and utility scripts.
    ├── __init__.py
    └── cli_styling.py      # Functions for adding color/styling to CLI output (e.g., using Rich or similar).
```

## 3. File Descriptions

### Root Directory

*   **`main.py`**:
    *   The primary execution file.
    *   Initializes the application, reads configuration from `.env`, sets up the CLI environment, and kicks off the `plan_generator` flow.
    *   Expected command execution: `python3 main.py`.

*   **`.env`**:
    *   Used to load environment variables at startup.
    *   Should contain necessary configuration placeholders, though API keys are preferably loaded securely from `data/api_keys.json` after initial user input, respecting the requirement that keys are never hardcoded. Example content might include base URLs or default path settings if needed.

*   **`requirements.txt`**:
    *   Lists all external Python dependencies (e.g., `requests`, a specific CLI styling library like `rich`, potentially an environment variable handler like `python-dotenv`).

*   **`README.md`**:
    *   Project introduction, setup instructions (including setting up OpenRouter keys), and usage examples (`python3 main.py`).

### `core/` Directory

*   **`core/ai_interaction.py`**:
    *   Handles all HTTP requests to the OpenRouter API using the specified free model (`deepseek-r1-0528:free`).
    *   Implements logic for **API Key Rotation**: Detects rate limit/quota errors and automatically switches to the next available key in the rotation list managed by `persistence.py`.
    *   Manages request formatting, including system instructions based on `config/default_prompts.py`.

*   **`core/plan_generator.py`**:
    *   The brain of the application.
    *   Orchestrates the **AI Interaction Flow**: Presents the initial prompt, manages the turn-based conversation, processes AI responses, and injects required follow-up questions based on the defined requirements categories (Data Sources, Security, Performance, Tech Stack).
    *   Handles the integration between user input, AI suggestions, and persistence saving.
    *   Ensures the final output adheres to the Markdown format requirement.

*   **`core/cli_handler.py`**:
    *   Uses Python's `argparse` or similar library to manage command-line arguments.
    *   Handles the initial setup checks (e.g., checking if API keys are present).
    *   Initializes styling based on `utils/cli_styling.py`.

*   **`core/persistence.py`**:
    *   Implements **Error Handling and Persistence**.
    *   Manages reading and writing the list of API keys from/to `data/api_keys.json`.
    *   Handles saving and loading of the current conversation history (`session_history/`) to allow resuming work. This ensures partially completed plans are saved.

### `config/` Directory

*   **`config/settings.py`**:
    *   Defines constants: Default OpenRouter model to target (`deepseek-r1-0528:free`), the maximum number of API keys to attempt rotation (5), and default file paths.

*   **`config/default_prompts.py`**:
    *   Contains the boilerplate text for the initial system prompt that establishes the AI's role as a requirements engineer.
    *   Holds the structure for the fixed set of follow-up questions needed to gather comprehensive requirements across the specified categories.

### `data/` Directory

*   **`data/session_history/`**:
    *   A folder where serialized JSON objects representing specific sessions (identified perhaps by a timestamp or UUID) will be stored, containing the dialogue history for resumption.

*   **`data/api_keys.json`**:
    *   Stores the user-provided OpenRouter API keys securely (though the mechanism for *true* encryption is external to this structure definition, the location must be defined). This file is read by `persistence.py`.

### `utils/` Directory

*   **`utils/cli_styling.py`**:
    *   Contains helper functions to present information clearly and attractively in the terminal, fulfilling the "styling" expectation of the CLI interface. This abstracts dependency on specific styling libraries.

## Database Schema Design
# Schema Design: markdown-gen

This document outlines the proposed data model and persistence strategy for the `markdown-gen` CLI application. Given the application's focus on session management, configuration persistence (API keys), and saving partially completed project plans, a hybrid persistence strategy leveraging both a lightweight relational database (SQLite) for structured data and JSON files for configuration/history is proposed.

## 1. Data Models

We define three primary data entities: `Configuration`, `Session`, and `ConversationTurn`.

### 1.1. Configuration Model (Stores Application Settings and API Keys)

This model manages global settings, primarily for API key rotation and general application behavior. Stored persistently, likely in a single SQLite table or a dedicated configuration JSON file.

| Field Name | Data Type | Description | Constraints |
|---|---|---|---|
| `config_id` | INTEGER | Primary Key | PRIMARY KEY, AUTOINCREMENT |
| `api_key_value` | TEXT | The actual OpenRouter API key string. | NOT NULL |
| `is_active` | BOOLEAN | Flag indicating if this key is currently in rotation use. | Default TRUE |
| `usage_count` | INTEGER | Tracks how many times this key has been used (for rudimentary quota monitoring). | Default 0 |
| `last_used_timestamp` | TEXT (ISO 8601) | Timestamp of the last time this key was successfully used. | NULLABLE |

### 1.2. Session Model (Stores Metadata for Each Project Planning Session)

Represents a single instance of the user planning an AI coding project.

| Field Name | Data Type | Description | Constraints |
|---|---|---|---|
| `session_id` | TEXT | Unique identifier for the session (e.g., UUID or timestamp + project name hash). | PRIMARY KEY |
| `project_title` | TEXT | User-defined title for the project being planned. | NOT NULL |
| `initial_prompt` | TEXT | The user's very first description of the application. | NOT NULL |
| `start_time` | TEXT (ISO 8601) | When the session began. | NOT NULL |
| `last_updated_time` | TEXT (ISO 8601) | Timestamp of the last interaction or save. | NOT NULL |
| `status` | TEXT | Current status (e.g., \"IN_PROGRESS\", \"COMPLETED\", \"ABORTED\"). | Default \"IN_PROGRESS\" |
| `final_output_path` | TEXT | Path where the final markdown document was saved (if completed). | NULLABLE |

### 1.3. ConversationTurn Model (Stores the Dialogue History for Context)

Crucial for persistence and resuming work, this table stores the back-and-forth interaction between the user and the AI.

| Field Name | Data Type | Description | Constraints |
|---|---|---|---|
| `turn_id` | INTEGER | Primary Key for the specific turn. | PRIMARY KEY, AUTOINCREMENT |
| `session_id` | TEXT | Foreign Key linking to the parent `Session`. | NOT NULL, FOREIGN KEY (Session) |
| `sequence_number` | INTEGER | Order of the turn within the session. | NOT NULL |
| `speaker` | TEXT | \"USER\" or \"AI\". | NOT NULL |
| `content` | TEXT | The text of the message (user input or AI response/question). | NOT NULL |
| `timestamp` | TEXT (ISO 8601) | When this turn occurred. | NOT NULL |
| `is_ai_suggestion` | BOOLEAN | True if the user triggered an AI suggestion during their input turn. | Default FALSE |

## 2. Relationships and Dependencies

1.  **One-to-Many (Session to ConversationTurn):** A single `Session` is composed of many sequential `ConversationTurn` records. The `session_id` links them.
2.  **Configuration Independence:** The `Configuration` model stands separate, managing global resources (API Keys) rather than session-specific data.

## 3. Persistence Strategy Details

### 3.1. Database Selection

**SQLite** is chosen for primary persistence due to its zero-configuration nature, ideal for a CLI application, and its strong support for structured relational data (Sessions and Conversation History).

### 3.2. Error Handling and Resilience

*   **Network/API Failures:** All calls involving OpenRouter will be wrapped in retry logic (e.g., exponential backoff). If the call fails due to network issues or temporary API errors, the application will notify the user, attempt a retry based on configured limits, and **persist the current state** (`Session` and latest `ConversationTurn`) before retrying or exiting gracefully.
*   **Key Rotation:** The application will maintain a list of active keys from the `Configuration` model. Upon receiving a 429 (Rate Limit) or specific quota error from OpenRouter, the currently used key will be flagged as used (incrementing `usage_count`) or temporarily deactivated, and the system will immediately attempt to rotate to the next active key in a round-robin fashion.

### 3.3. API Key Storage Security

API keys **must not** be hardcoded. They will be stored encrypted in the SQLite database or managed via a dedicated, OS-specific credential store if available (though SQLite is the baseline requirement). The application must provide a CLI command (`markdown-gen config --add-key <key>`) to inject keys securely.

## 4. AI Interaction Flow Persistence

The core of resuming work relies on the `ConversationTurn` table. When the user restarts the application:

1.  The app prompts the user to resume the last `IN_PROGRESS` session (`session_id`).
2.  If resumed, the application reconstructs the full context by querying all `ConversationTurn` records for that `session_id`, ordered by `sequence_number`.
3.  This reconstructed history is serialized and sent to the OpenRouter model to maintain the thread of questioning and refinement, ensuring the AI understands the context of previous requirements.

## 5. Specific Configuration for AI Interaction

The persistent structure must support the model specification:

*   **Model Specification Storage:** The currently selected model (`deepseek-r1-0528:free`) will be stored as a configuration setting within the `Configuration` model (or a dedicated `app_settings` table) to ensure consistency across sessions.

## User Flow
# User Flow Document: markdown-gen CLI Application

## 1. Overview

This document details the user journeys and interaction patterns for the `markdown-gen` Command Line Interface (CLI) application. The primary goal of `markdown-gen` is to guide the user through defining an AI coding project by systematically querying requirements, leveraging an OpenRouter free model (e.g., `deepseek-r1-0528:free`), and outputting a structured Markdown planning document suitable for ingestion by AI coding agents.

## 2. Initialization and Entry Point

**User Action:** User invokes the CLI application.
**System Response:** The CLI initializes, checks for necessary configuration (API keys), and presents the main prompt.

**Flow Diagram Notation:**
*   `[ ]`: System State/Screen
*   `( )`: User Action
*   `->`: Transition

**Flow 1.1: Application Start**

```
[CLI Initialization]
    -> Check for necessary configuration (OpenRouter API Keys).
    -> If keys are missing: Display configuration error/prompt and exit or guide user to configuration step (See Section 2.2).
    -> If keys present: Display Welcome Message and Main Menu.
[Welcome Screen]
    > Welcome to markdown-gen! Create your AI Project Plan.
    > Available commands:
    >   start    - Begin a new project plan generation session.
    >   resume   - Load the last saved session (if available).
    >   config   - Manage OpenRouter API Keys.
    >   help     - Display help information.
(User types 'start')
-> Transition to Flow 2.1 (Initial Project Description Input)
```

**Flow 1.2: Configuration Management (API Keys)**

This flow handles the secure management of OpenRouter API keys, which is critical for operation.

```
[Main Menu]
(User types 'config')
-> Transition to [API Key Management Screen]
[API Key Management Screen]
    > Current Keys Loaded: [N] (List placeholder/count)
    > Options:
    >   add      - Add a new API key (will be stored securely).
    >   list     - Display current keys (masked).
    >   remove [index] - Remove a specific key.
    >   back     - Return to Main Menu.
(User types 'add')
    -> Prompt: Enter OpenRouter API Key:
(User inputs key securely)
    -> System stores key securely (e.g., environment variables, encrypted local storage).
    -> Confirmation message: Key added successfully.
-> Return to [API Key Management Screen]
```

## 3. Core Generation Flow: Defining the Project Plan

This is the primary user journey where the AI interaction occurs.

**Flow 2.1: Initial Project Description Input**

```
[Welcome Screen]
(User types 'start')
-> Transition to [Project Description Input Screen]
[Project Description Input Screen]
    > Please describe the AI application you intend to build (e.g., \"A tool to automatically generate Python unit tests for Flask apps\"):
(User types detailed description)
    -> System validates input length.
    -> System persists initial description as Session State 1/5.
-> Transition to Flow 2.2 (AI Requirement Elicitation)
```

**Flow 2.2: AI Requirement Elicitation Loop (Iterative Questioning)**

The system will initiate the AI interaction using the fixed set of requirements categories, dynamically adjusting based on the initial input.

**Fixed Requirement Categories (Used to structure the initial AI prompt context):**
1.  Data Sources
2.  Security Needs
3.  Performance Benchmarks
4.  Specific Libraries/Frameworks (for the target project)
5.  Tech Stack (for the target project)

```
[AI Requirement Elicitation Loop]
State: Session Active (Progress: 1/5)

Step 1: System prepares the first combined prompt:
    A. Initial Project Description (from Flow 2.1)
    B. Instruction to focus on the first category (e.g., "Data Sources")
    C. Instruction to ask clarifying follow-up questions *only* related to that category, or proceed to the next category if the user provides sufficient detail.
    D. Instruction to format the response as a prompt for the user, clearly indicating the current stage.

(System calls OpenRouter API using 'deepseek-r1-0528:free')
    -> Handle API Errors (Rate limit detection -> Key Rotation; Network error -> Retry/Notify).

[AI Output Display]
    > AI System: Based on your description, let's focus on Data Sources. Do you anticipate external APIs, local files, or specialized datasets? Please answer or type 'suggest' for an AI-generated answer based on the project scope.

(User Input Options:)
    A) User types answer (e.g., "We need to read local YAML configuration files.")
    B) User types 'suggest'
        -> System sends 'suggest' signal back to AI for the current category.
        -> AI generates a comprehensive answer for the category.
    C) User provides detailed answer covering multiple categories.

(Upon receiving user/AI response for the current category)
    -> System parses the response, updates the structured plan draft, and saves the session state.
    -> If AI response was insufficient or user input suggests missing details in the next category:
        -> Increment category index (e.g., Move from Data Sources to Security Needs).
        -> Loop back to Step 1 (System prepares prompt for the next category).
    -> If all 5 fixed categories are sufficiently covered OR the user explicitly types 'finish':
        -> Transition to Flow 2.3 (Final Review and Output)
```

**Flow 2.3: Final Review and Output Generation**

```
[Final Review Stage]
    > AI System: I have gathered requirements across all key areas. Here is the compiled draft of your Project Plan document. Please review the generated Markdown summary below.

[Display Compiled Draft Markdown (Preview)]
    > [Markdown Content Preview Snippet]

    > Options:
    >   finalize   - Save the plan and exit.
    >   edit [section] - Re-enter the AI elicitation loop for a specific section (e.g., edit 'Performance').
    >   discard    - Exit without saving.

(User types 'finalize')
    -> System generates the final Markdown file structure, including all captured data, categorized under: Project Summary, Data Sources, Security, Performance, Libraries, Tech Stack.
    -> System saves the file using a filename derived from the initial description (e.g., `ai_project_plan_YYYYMMDD_HHMMSS.md`).
    -> Success Message: "Plan generated successfully: ai_project_plan_....md. You can now paste this into your coding agent."
-> Transition to [Welcome Screen]

(User types 'edit Performance')
    -> System sets the current AI category back to 'Performance Benchmarks'.
    -> Transition back to Flow 2.2 (AI Requirement Elicitation Loop, starting at the specified section).
```

## 4. Error Handling and Persistence Flow

**Flow 3.1: Session Persistence and Resume**

```
[Any stage during Flow 2.2 or 2.3]
(System detects application exit (e.g., Ctrl+C) or API failure requiring restart)
    -> System saves the current state (initial description + all captured Q&A pairs) to a local persistence file (e.g., `session_state.json`).
    -> Application terminates or attempts graceful recovery.

[Welcome Screen]
(User types 'resume')
-> System checks for `session_state.json`.
    -> If file exists: Load state, display current progress ("Resuming session started on [Date]"). Transition back to the last active point in Flow 2.2.
    -> If file does not exist: Error message: "No active session found." Return to Welcome Screen.
```

**Flow 3.2: API Failure and Key Rotation**

This occurs internally during the API call within Flow 2.2.

```
[Internal System Process - API Call]
(API Call Fails)
    Case A: Rate Limit / Quota Exceeded Error (Specific HTTP 429 or OpenRouter error code)
        -> System checks if Key Rotation is enabled/available.
        -> If yes: Automatically select the next available API key (round-robin/fallback). Log the key switch. Retry the identical API call.
        -> If no keys left: Display Error: "All API keys exhausted or rate limited. Please configure more keys via 'config'." Terminate current generation attempt. Save current state (Flow 3.1).
    Case B: Network Error / Timeout
        -> Display Notification: "Network interruption detected. Will retry in 5 seconds..."
        -> Wait 5 seconds.
        -> Retry the identical API call. (Repeat up to N times, e.g., 3 retries).
        -> If all retries fail: Display Error: "Failed to connect to OpenRouter. Check connection or keys." Terminate current generation attempt. Save current state (Flow 3.1).
    Case C: General Application Error (Malformed Request)
        -> Display Error: "An internal error occurred during AI communication. Saving progress." Save current state (Flow 3.1).
```

## Styling Guidelines
# markdown-gen Styling Guidelines

## 1. Introduction

This document outlines the styling guidelines for the `markdown-gen` Command Line Interface (CLI). As a console application, our styling focuses on readability, clarity, and effective presentation of structured information (the generated markdown plan) within the terminal environment. We aim for a functional, high-contrast, and professional aesthetic suitable for developers and technical users.

## 2. Design Principles for CLI Output

The styling must adhere to the following core principles:

*   **Readability First:** High contrast between text and background is paramount. Avoid overly decorative or low-contrast color combinations.
*   **Structure Over Aesthetics:** Use formatting (bolding, lists, dividers) to delineate different sections of the interaction (User Input, AI Response, System Notifications) rather than relying purely on complex visual effects.
*   **Consistency:** All prompts, errors, and final outputs must follow predictable styling patterns.

## 3. Color Palette (ANSI Escape Codes)

We will primarily utilize standard, universally supported ANSI escape codes for coloring terminal output. The chosen palette prioritizes accessibility and standard developer terminal themes (light or dark).

| Element | Purpose | Foreground Color Code | Notes |
| :--- | :--- | :--- | :--- |
| Primary Prompt | User input indicator, CLI invocation display. | `\033[36m` (Cyan) | Used for user-facing interaction prompts. |
| AI Response Content | The core markdown generated by the AI. | `\033[37m` (White/Default) | Neutral color for the main content body. |
| System Information | Status messages, setup instructions, key rotation details. | `\033[33m` (Yellow) | Non-critical feedback, warnings, or setup hints. |
| Success/Confirmation | Operation successful, plan saved. | `\033[32m` (Green) | Positive feedback indicators. |
| Error/Failure | Network errors, API key issues, validation failures. | `\033[31m` (Red) | Critical alerts requiring user attention. |
| Section Dividers | Visual separation between interaction turns. | `\033[90m` (Bright Black/Grey) | Subtle separators. |

**Reset Code:** All styling sequences must conclude with the reset code: `\033[0m`.

## 4. Typography and Formatting

Since standard terminal fonts are used, we rely on intensity and structural formatting:

*   **Bolding (`\033[1m`):** Used sparingly to emphasize key terms, command names, or crucial warnings (e.g., **RATE LIMIT EXCEEDED**).
*   **Italics/Dim (Not universally supported; avoid):** Use bolding or color saturation instead of attempting italics.
*   **Block Quotes (for AI output within the CLI):** The final markdown content generated by the AI should be visually separated, perhaps by surrounding it with grey dividers and ensuring it uses the default (white) text color for maximum fidelity when pasted.

### 4.1. Specific Element Styling

#### 4.1.1. Initial Invocation Display

When the user runs the command, the application greeting should be prominent:

```
\033[1;36m=======================================\033[0m
\033[1;36m|          markdown-gen Initializing      |\033[0m
\033[1;36m=======================================\033[0m

```

#### 4.1.2. User Prompts

All questions posed to the user (either for initial input or refinement) should use the Primary Prompt color (Cyan) and indicate required action:

```
\033[36m[Input Required]\033[0m Describe your AI coding project goal: 
> 
```

#### 4.1.3. AI Generation Status

When waiting for the OpenRouter API:

```
\033[90m... Contacting deepseek-r1-0528:free via OpenRouter ...\033[0m
```

#### 4.1.4. Error Handling Output

Errors must be immediate and visually striking (Red):

```
\033[1;31m[ERROR]\033[0m API Key rotation failed. Please verify configuration. Continuing with next available key.
```

#### 4.1.5. Persistence and Key Management Notices

Messages related to saving state or managing API keys use Yellow:

```
\033[33m[Persistence]\033[0m Conversation history saved to ./session_state.json.
```

## 5. UI/UX Flow Styling Notes

The CLI interaction flow requires clear delineation between system actions and generated content:

1.  **Question/Prompt (Cyan):** Clear instruction to the user.
2.  **User Input (Default/No Styling):** What the user types.
3.  **Divider (Grey):** Separates user input from the next system step.
4.  **AI Output (White/Default):** The resulting markdown fragment or response text.

**Example Turn Style:**

```
\033[36m[AI Prompt]\033[0m Regarding security, what specific data sources will this AI application interact with?
> [User Types Answer Here]
\033[90m--------------------------------------------------\033[0m
\033[37m[AI Response Segment]\033[0m
As an AI planning agent, I suggest listing all external APIs or databases required for the target application architecture...
\033[0m
```

## 6. Styling for Final Markdown Output

The final generated file must conform to standard Markdown syntax. No special CLI styling (colors, bolding beyond standard markdown `**bold**`) should be embedded in the content intended for external AI agents (like opencode). The CLI should only display the resulting text cleanly, often bracketed by a success message.
