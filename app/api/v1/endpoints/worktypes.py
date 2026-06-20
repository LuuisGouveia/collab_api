from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.worktype import (
    WorkTypeResponse,
    WorkTypeCreate,
    WorkTypeUpdate,
    WorkTypeDelete,
)
from app.crud.worktypes import (
    get_all_worktypes,
    create_worktype,
    update_worktype,
    delete_worktype,
    get_worktype_by_id,
)

router = APIRouter()

# GET


@router.get("/worktypes/", response_model=list[WorkTypeResponse])
def show_all_worktypes(db: Session = Depends(get_db)):
    return get_all_worktypes(db=db)


# POST


@router.post("/worktypes/search", response_model=WorkTypeResponse)
def search_worktype(data: WorkTypeDelete, db: Session = Depends(get_db)):
    return get_worktype_by_id(db=db, data=data)


@router.post("/worktypes/create", response_model=WorkTypeResponse)
def create_worktype_endpoint(data: WorkTypeCreate, db: Session = Depends(get_db)):
    result = create_worktype(db=db, worktype=data)
    return result


@router.post("/worktypes/update", response_model=WorkTypeResponse)
def update_worktype_endpoint(data: WorkTypeUpdate, db: Session = Depends(get_db)):
    result = update_worktype(db=db, worktype=data)
    return result


@router.post("/worktypes/delete", response_model=WorkTypeResponse)
def delete_worktype_endpoint(data: WorkTypeDelete, db: Session = Depends(get_db)):
    result = delete_worktype(db=db, worktype=data)
    return result
