# MCP Demo with LangChain

A small Python demonstration of connecting LangChain to multiple [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) servers.

The project exposes:

- A **math MCP server** over stdio with `add` and `multiply` tools.
- A **weather MCP server** over Streamable HTTP at `http://localhost:8000/mcp`.
- A LangChain agent that discovers tools from both servers and answers math and weather questions through Groq.

## Requirements

- Python 3.14 or newer
- A Groq API key
- [`uv`](https://docs.astral.sh/uv/) or Python's standard virtual-environment tooling

## Setup

From the project directory, create and activate a virtual environment:

```powershell
uv venv
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
uv pip install -r requirements.txt python-dotenv
```

Create a `.env` file in the project root:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

## Run

The weather server must be running before starting the client. Open two PowerShell terminals in the project directory.

In the first terminal:

```powershell
.\.venv\Scripts\Activate.ps1
python weather.py
```

The server listens on `http://localhost:8000/mcp`.

In the second terminal:

```powershell
.\.venv\Scripts\Activate.ps1
python client.py
```

The client starts the math server automatically using the active Python interpreter. It then asks the agent:

- `What is 5 + 300?`
- `What is the weather in New York?`

Expected output includes responses similar to:

```text
Math Response: 5 + 300 is 305.
Weather Response: The current weather in New York is sunny with a temperature of 25°C.
```

## Project Structure

```text
.
├── client.py       # LangChain agent and MCP client configuration
├── mathserver.py   # stdio MCP server for arithmetic tools
├── weather.py      # Streamable HTTP MCP server for weather
├── requirements.txt
├── pyproject.toml
└── src/
	└── mcpdemolangchain/
```

## How It Works

`client.py` creates a `MultiServerMCPClient` with two connections. The math server is launched as a subprocess over stdio. The weather server is reached over HTTP, so it must be started separately. The discovered tools are passed to LangChain's `create_agent`, which uses the Groq model to decide when to call them.

The weather tool currently returns a fixed placeholder response. It does not call a live weather API.

## Troubleshooting

### `ValueError: 'url' parameter is required`

Use the lowercase configuration key `url` for the Streamable HTTP connection:

```python
"weather": {
	"url": "http://localhost:8000/mcp",
	"transport": "streamable-http",
}
```

### Connection refused at port 8000

Start `weather.py` in another terminal and confirm that port 8000 is available.

### Missing `GROQ_API_KEY`

Check that `.env` is in the project root and contains a valid key. Do not commit `.env` or expose the key in source control.

