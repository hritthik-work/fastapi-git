from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from src.api.routes import router

app = FastAPI(title="FastAPI App")

app.include_router(router)


@app.get("/", include_in_schema=False)
def read_root() -> RedirectResponse:
    return RedirectResponse(url="/docs")
