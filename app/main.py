from fastapi import FastAPI
from app.api.v1.endpoints import clients
from app.api.v1.endpoints import worktypes

app = FastAPI(title="collab_api")

app.include_router(clients.router, prefix="/api/v1/endpoints", tags=["clients"])
app.include_router(worktypes.router, prefix="/api/v1/endpoints", tags=["worktypes"])


@app.get("/")
def root():
    return {"message": "API rodando!"}
