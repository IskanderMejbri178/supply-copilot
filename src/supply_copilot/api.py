from typing import Annotated

from fastapi import Depends, FastAPI, Response, status

from supply_copilot.config import Settings, get_settings
from supply_copilot.db import ping

app = FastAPI(title="Supply Copilot", version="0.1.0")


def database_is_up(settings: Annotated[Settings, Depends(get_settings)]) -> bool:
    return ping(settings.database_url)


@app.get("/health")
def health(
    response: Response,
    db_ok: Annotated[bool, Depends(database_is_up)],
) -> dict[str, str]:
    if not db_ok:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {"status": "degraded", "database": "down"}
    return {"status": "ok", "database": "up"}
