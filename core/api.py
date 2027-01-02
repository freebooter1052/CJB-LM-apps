"""The localhost API."""

import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.telemetry import TelemetryConfig

# FastAPI can export request data if certain environment variables are set.
# Everything stays local here, so all of it is off whatever the environment says.
NO_TELEMETRY: TelemetryConfig = {
    "tracing": False,
    "metrics": False,
    "logs": False,
    "operation_spans": False,
    "auto_configure": False,
}


def create_app(token: str) -> FastAPI:
    """Build the API. Every route requires `Authorization: Bearer <token>`."""
    expected = f"Bearer {token}".encode()

    def require_token(authorization: Annotated[str, Header()] = "") -> None:
        if not secrets.compare_digest(authorization.encode(), expected):
            raise HTTPException(
                status_code=401,
                detail="Missing or wrong token. Use the token shown when the backend started.",
            )

    # FastAPI's own docs pages would skip the token check, so they are off.
    app = FastAPI(
        title="CJB LM Apps",
        dependencies=[Depends(require_token)],
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
        telemetry=NO_TELEMETRY,
    )

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"backend": "ok"}

    return app
