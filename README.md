<p align="center">
  <img src="docs/images/readme/icon.svg" width="132" alt="FastAPI with Pydantic AI icon">
</p>

<h1 align="center">FastAPI with Pydantic AI</h1>

<p align="center">
  Send a typed HTTP request to a local model running in llama.cpp.
</p>

<p align="center">
  <img alt="Python 3.13+" src="https://img.shields.io/badge/Python-3.13%2B-3776AB?logo=python&amp;logoColor=white">
  <img alt="API FastAPI" src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&amp;logoColor=white">
  <img alt="Inference llama.cpp" src="https://img.shields.io/badge/Inference-llama.cpp-37517C">
  <a href="LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-228363"></a>
</p>

## The idea

A client only needs to send a message and optional instructions. [FastAPI](main.py) validates the [request](models.py), [Pydantic AI](ai_service.py) talks to the local model, and the caller receives the answer and model name as JSON.

[Read the original walkthrough](http://tomasrepcik.dev/blog/2025/2025-09-07-pydantic-ai-intro/)

## Prerequisites

1. **Python 3.13+**: This project requires Python 3.13 or later
2. **uv** for installing and running the Python project
3. **llama.cpp**: Install llama.cpp and download a chat model in GGUF format

   ```bash
   # macOS
   brew install llama.cpp

   # Start llama.cpp's OpenAI-compatible server. Replace the model path.
   # --alias must match LLAMA_CPP_MODEL below.
   llama-server -m /path/to/model.gguf --alias local-model --host 127.0.0.1 --port 8080
   ```

   Download a GGUF chat model from a trusted source such as Hugging Face. Add
   `-ngl 99` to the command when using a supported GPU and you want to offload
   layers to it.

## Installation

1. **Clone the repository**:

   ```bash
   git clone https://github.com/Foxpace/fastapi-pydantic-ai-example.git
   cd fastapi-pydantic-ai-example
   ```

2. **Install dependencies**:

   ```bash
   uv sync
   ```

3. **Configure environment**:

   ```bash
   # Copy the example environment file
   cp .env.example .env
   
   # Edit .env to match your setup
   # The default configuration should work if llama-server is running locally
   ```

## Configuration

The application can be configured via environment variables:

```bash
LLAMA_CPP_BASE_URL=http://localhost:8080/v1  # llama-server OpenAI API URL
LLAMA_CPP_MODEL=local-model                    # Value passed to --alias

API_HOST=0.0.0.0                        # Server host
API_PORT=8000                           # Server port
API_RELOAD=true                         # Enable auto-reload (development)

LOG_LEVEL=info                          # Logging level
```

## Usage

### Start the Server

```bash
uv run python main.py

# Or
uv run uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

### Send a request

With both servers running, try the [interactive docs](http://localhost:8000/docs) or send a request from another terminal.

```sh
curl -X POST http://localhost:8000/ai \
  -H 'Content-Type: application/json' \
  -d '{"message":"Why is the sky blue?","instructions":"Use one sentence."}'
```

The response includes `response` and `model`. See [models.py](models.py) for the field definitions.
