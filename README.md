# markdown-gen

A CLI tool to generate comprehensive AI project plans using OpenRouter's free model (meta-llama/llama-3.2-3b-instruct:free).

## Installation

1. Clone or download the project.
2. Install dependencies: `pip install -r requirements.txt`

## Setup

1. Run the app: `python3 main.py`
2. First time, configure API key: choose `config` and `add` your OpenRouter API key.
   - Get a free API key from [OpenRouter](https://openrouter.ai/)
   - Placeholder in code: replace `OPENROUTER_API_KEY_PLACEHOLDER` in `config/settings.py` if needed, but better use config command.

## Usage

- `start`: Begin a new project plan.
- `resume`: Resume the last session.
- `config`: Manage API keys.
- `help`: Show help.

The tool will guide you through describing your project and gathering requirements via AI interaction, then generate a detailed Markdown plan document.