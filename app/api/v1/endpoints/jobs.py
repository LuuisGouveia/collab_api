from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.job import (
    JobResponse,
    JobCreate,
    JobUpdate,
    JobDelete,
)
from app.crud.jobs import (
    get_all_jobs,
    create_job,
    update_job,
    delete_job,
    get_job_by_id,
)

router = APIRouter()

# GET


@router.get("/jobs/", response_model=list[JobResponse])
def show_all_jobs(db: Session = Depends(get_db)):
    return get_all_jobs(db=db)


# POST


@router.post("/jobs/search", response_model=JobResponse)
def search_job(data: JobDelete, db: Session = Depends(get_db)):
    return get_job_by_id(db=db, data=data)


@router.post("/jobs/create", response_model=JobResponse)
def create_job_endpoint(data: JobCreate, db: Session = Depends(get_db)):
    result = create_job(db=db, data=data)
    return result


@router.post("/jobs/update", response_model=JobResponse)
def update_job_endpoint(data: JobUpdate, db: Session = Depends(get_db)):
    result = update_job(db=db, data=data)
    return result


@router.post("/jobs/delete", response_model=JobResponse)
def delete_job_endpoint(data: JobDelete, db: Session = Depends(get_db)):
    result = delete_job(db=db, data=data)
    return result
