from fastapi import FastAPI
from app.api.v1.endpoints import clients
from app.api.v1.endpoints import worktypes
from app.api.v1.endpoints import pricerule
from app.api.v1.endpoints import jobs
from app.api.v1.endpoints import invoices
from app.api.v1.endpoints import dentists
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="collab_api")

origins = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(clients.router, prefix="/api/v1/endpoints", tags=["clients"])
app.include_router(worktypes.router, prefix="/api/v1/endpoints", tags=["worktypes"])
app.include_router(pricerule.router, prefix="/api/v1/endpoints", tags=["price-rules"])
app.include_router(jobs.router, prefix="/api/v1/endpoints", tags=["jobs"])
app.include_router(invoices.router, prefix="/api/v1/endpoints", tags=["invoices"])
app.include_router(dentists.router, prefix="/api/v1/endpoints", tags=["dentists"])

@app.get("/")
def root():
    return {"message": "API rodando!"}
