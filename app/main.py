from fastapi import FastAPI
from app.api.v1.endpoints import clients


app = FastAPI(title="collab_api")

app.include_router(clients.router, prefix="/api/v1/endpoints", tags=["clients"])


@app.get("/")
def root():
    return {"message": "API rodando!"}
