# FastAPI Pydantic AI Example

Full article here: <http://tomasrepcik.dev/blog/2025/2025-09-07-pydantic-ai-intro/>

A simple FastAPI application demonstrating integration with Pydantic AI using llama.cpp for local AI model inference.

## Prerequisites

1. **Python 3.13+**: This project requires Python 3.13 or later
2. **llama.cpp**: Install llama.cpp and download a chat model in GGUF format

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
   git clone <repository-url>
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
python main.py

# Or
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Test the Implementation

Run the test script to verify everything works:

```bash
python test_implementation.py
```

### API Endpoints

Once the server is running, you can access:

- **Interactive Docs**: <http://localhost:8000/docs>
- **Chat Endpoint**: <http://localhost:8000/ai>
