# repeater

WebSocket message repeater with a simple browser client.

## Run

```bash
uv sync # Install dependencies and create virtual environment
uv run uvicorn app:app --host 0.0.0.0 --port 8080
```

Open the client and connect to a room on the server.