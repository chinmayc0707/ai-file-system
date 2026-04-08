# AI File System Agent

## Overview

This project implements an AI-powered terminal agent capable of navigating directories, executing system commands, and assisting in running complex workflows using natural language instructions.

The agent integrates a locally running LLM (via Ollama) with tool-calling capabilities, allowing it to translate user prompts into executable shell commands.

---

## Key Features

- Natural language interface for file system operations
- Executes shell commands dynamically using AI decisions
- Streaming responses in terminal using Rich UI
- Tool-calling architecture using LangChain
- Token-aware context handling to avoid overflow
- Works with local LLMs via Ollama (no cloud dependency required)

---

## Architecture

The system is structured around three main components:

### 1. LLM Engine
- Uses `ChatOllama` to connect to a locally hosted model
- Supports streaming responses
- Binds tools for function execution

### 2. Tool System
- Currently includes:
  - `run_command`: Executes shell commands using `subprocess`
- Easily extendable to support additional tools like file operations

### 3. Interaction Loop
- Accepts user input continuously
- Sends conversation context to the LLM
- Streams responses in real time
- Detects and executes tool calls
- Feeds results back into the conversation

---

## Workflow

1. User enters a command in natural language
2. Message is appended to conversation history
3. LLM processes input and decides:
   - Respond directly, or
   - Call a tool (`run_command`)
4. If a tool is called:
   - Command is executed
   - Output is returned to the LLM
5. Final response is streamed to the terminal

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/chinmayc0707/ai-file-system.git
cd ai-file-system
```

### 2. Install Dependencies

```bash
pip install langchain langchain-ollama langchain-openai rich python-dotenv tiktoken requests
```

### 3. Install and Run Ollama

Ensure Ollama is installed and running locally.

Start the Ollama server:

```bash
ollama serve
```

Pull a model (example):

```bash
ollama pull mistral
```

---

## Configuration

Create a `.env` file in the root directory with the following:

```
OLLAMA_MODEL=mistral
OLLAMA_BASE_URL=http://localhost:11434
```

---

## Usage

Run the agent:

```bash
python ollama_agent.py
```

### Example Commands

- `list all files in this directory`
- `create a new folder named test`
- `show current working directory`
- `run python file main.py`

To exit:

```bash
/bye
```

---

## Important Notes

- Designed for Windows command execution (uses `subprocess.run` with shell)
- Commands are executed directly on your system — use cautiously
- Ensure the selected Ollama model supports tool calling behavior

---

## Extending the Project

You can extend functionality by adding more tools:

- File creation and editing
- Directory management
- Git operations
- Network requests

Then bind them:

```python
tools = [run_command, new_tool]
llm = llm.bind_tools(tools)
```

---

## Limitations

- Limited safety checks for command execution
- Depends on LLM capability for accurate tool usage
- Context summarization logic is minimal

---

## License

This project is open for educational and experimental use.

---

## Author

Chinmay C Bhat
