from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.clients import ClientResponse, ClientCreate
from app.crud.clients import get_all_clients, create_client
from app.models.Client import Client

router = APIRouter()


@router.get("/clients/", response_model=list[ClientResponse])
def show_all_clients(db: Session = Depends(get_db)):
    return get_all_clients(db=db)


@router.post("/clients/create", response_model=ClientResponse)
def create_client_endpoint(data: ClientCreate, db: Session = Depends(get_db)):
    result = create_client(db=db, client=data)
    return result
