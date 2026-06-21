from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.invoice import (
    InvoiceResponse,
    InvoiceCreate,
    InvoiceUpdate,
    InvoiceDelete,
)
from app.crud.invoices import (
    get_all_invoices,
    create_invoice,
    update_invoice,
    delete_Invoice,
    get_invoice_by_id,
)

router = APIRouter()

# GET


@router.get("/invoices/", response_model=list[InvoiceResponse])
def show_all_Invoices(db: Session = Depends(get_db)):
    return get_all_invoices(db=db)


# POST


@router.post("/invoices/search", response_model=InvoiceResponse)
def search_Invoice(data: InvoiceDelete, db: Session = Depends(get_db)):
    return get_invoice_by_id(db=db, data=data)


@router.post("/invoices/create", response_model=InvoiceResponse)
def create_invoice_endpoint(data: InvoiceCreate, db: Session = Depends(get_db)):
    result = create_invoice(db=db, data=data)
    return result


@router.post("/invoices/update", response_model=InvoiceResponse)
def update_invoice_endpoint(data: InvoiceUpdate, db: Session = Depends(get_db)):
    result = update_invoice(db=db, data=data)
    return result


@router.post("/invoices/delete", response_model=InvoiceResponse)
def delete_invoice_endpoint(data: InvoiceDelete, db: Session = Depends(get_db)):
    result = delete_Invoice(db=db, data=data)
    return result
