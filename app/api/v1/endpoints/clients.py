from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.clients import ClientResponse
from app.crud.clients import get_all_clients


router = APIRouter()

@router.get("/clients/", response_model=ClientResponse)
def show_all_clients(db:Session = Depends(get_db)):
    results = get_all_clients(db=db)
    print(results)
    return results
