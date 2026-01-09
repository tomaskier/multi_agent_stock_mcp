# Stock Analysis Agent (Google ADK)

This project is an AI-powered stock analysis agent built using the **Google Agent Development Kit (ADK)**. It allows switching between **Google Gemini** and **OpenAI GPT** models via a configuration file.

## Features
- **Multi-Provider Support**: Choose between Google and OpenAI LLMs.
- **Seller Agent**: Analyzes stock fundamentals, news, and analyst recommendations.
- **Buyer Agent**: Investment Strategist that recommends replacement stocks if a SELL decision is reached.
- **Google ADK Dev UI**: A rich web interface for interacting with and debugging agents.
- **Memory**: Persistent session-based memory for agent conversations.
- **Yahoo Finance Integration**: Uses `mcp-yahoo-finance` for real-time market data.

## Installation

1.  **Clone the repository**.
2.  **Install dependencies** using `uv`:
    ```powershell
    uv sync
    ```
3.  **Set up environment variables**:
    Create a `.env` file and add your API keys:
    ```env
    GOOGLE_API_KEY=your_google_key_here
    OPENAI_API_KEY=your_openai_key_here
    ```

## Configuration

You can select your preferred LLM provider in [config.yaml](file:///c:/Users/Dell/Documents/TOMAS/stock_agent_mcp/config.yaml):

```yaml
provider: google  # Change to 'openai' to use GPT
models:
  google: "gemini-2.0-flash-exp"
  openai: "openai/gpt-4o-mini"
```

## Usage

### Launch the ADK Interface
Run the following command to start the web-based developer UI:
```powershell
uv run python adk_ui.py
```

Open your browser at [http://127.0.0.1:8000/dev-ui/](http://127.0.0.1:8000/dev-ui/) and select the `stock_analysis` app to start chatting.

## Project Structure
- `stock_analysis/agent.py`: Core agent definitions and logic.
- `adk_ui.py`: FastAPI server to launch the ADK Dev UI.
- `config.yaml`: Configuration for LLM providers and models.
- `pyproject.toml`: Project configuration and dependencies.
