from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.clients import ClientResponse, ClientCreate, ClientDelete, ClientUpdate
from app.crud.clients import (
    get_all_clients,
    create_client,
    update_client,
    get_client_by_id,
    delete_client,
)
from app.models.Client import Client

router = APIRouter()

# GET


@router.get("/clients/", response_model=list[ClientResponse])
def show_all_clients(db: Session = Depends(get_db)):
    return get_all_clients(db=db)


# POST


@router.post("/clients/search", response_model=list[ClientResponse])
def search_clients(data: ClientDelete, db: Session = Depends(get_db)):
    return get_client_by_id(db=db, data=data)


@router.post("/clients/create", response_model=ClientResponse)
def create_client_endpoint(data: ClientCreate, db: Session = Depends(get_db)):
    result = create_client(db=db, client=data)
    return result


@router.post("/clients/update", response_model=ClientResponse)
def update_client_endpoint(data: ClientUpdate, db: Session = Depends(get_db)):
    result = update_client(db=db, client=data)
    return result


@router.post("/clients/delete", response_model=ClientResponse)
def delete_client_endpoint(data: ClientDelete, db: Session = Depends(get_db)):
    result = delete_client(db=db, client=data)
    return result
