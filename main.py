
from fastapi import FastAPI

from adapters.http.controllers import router
from config.settings import settings


app = FastAPI(
    title="Hexagonal Orders API",
    description="Orders service using Ports & Adapters architecture",
    version="1.0.0"
)

app.include_router(router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
