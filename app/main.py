from fastapi import FastAPI


app = FastAPI(title="collab_api")

app.include_router(clients.router, prefix="/api/v1", tags=["clients"])


@app.get("/")
def root():
    return {"message": "API rodando!"}
