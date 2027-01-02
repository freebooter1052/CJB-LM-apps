"""Run the backend in development: `uv run python -m core.dev`."""

import secrets
import socket

import uvicorn

from core.api import create_app


def main() -> None:
    token = secrets.token_urlsafe(32)
    # Port 0 asks Windows for any free port. 127.0.0.1 keeps it on this PC only.
    with socket.create_server(("127.0.0.1", 0)) as server_socket:
        port = server_socket.getsockname()[1]
        print("Backend starting. To check it, paste this in a second PowerShell window:\n")
        print(
            f"  Invoke-RestMethod http://127.0.0.1:{port}/api/health "
            f'-Headers @{{ Authorization = "Bearer {token}" }}\n'
        )
        print("Press Ctrl+C to stop.", flush=True)
        uvicorn.Server(uvicorn.Config(create_app(token))).run(sockets=[server_socket])


if __name__ == "__main__":
    main()
