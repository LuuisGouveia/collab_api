from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.dentist import DentistResponse, DentistCreate, DentistDelete, DentistUpdate
from app.crud.dentists import (
    get_all_dentists,
    create_dentist,
    update_dentist,
    get_dentist_by_id,
    delete_dentist,
)
from app.models.Dentist import Dentist

router = APIRouter()

# GET


@router.get("/dentists/", response_model=list[DentistResponse])
def show_all_dentists(db: Session = Depends(get_db)):
    return get_all_dentists(db=db)


# POST


@router.post("/dentists/search", response_model=list[DentistResponse])
def search_dentists(data: DentistDelete, db: Session = Depends(get_db)):
    return get_dentist_by_id(db=db, data=data)


@router.post("/dentists/create", response_model=DentistResponse)
def create_dentist_endpoint(data: DentistCreate, db: Session = Depends(get_db)):
    result = create_dentist(db=db, dentist=data)
    return result


@router.post("/dentists/update", response_model=DentistResponse)
def update_dentist_endpoint(data: DentistUpdate, db: Session = Depends(get_db)):
    result = update_dentist(db=db, dentist=data)
    return result


@router.post("/dentists/delete", response_model=DentistResponse)
def delete_dentist_endpoint(data: DentistDelete, db: Session = Depends(get_db)):
    result = delete_dentist(db=db, dentist=data)
    return result
