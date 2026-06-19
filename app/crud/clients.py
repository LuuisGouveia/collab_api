from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.Client import Client
from app.schemas.clients import ClientCreate



def get_all_clients(db: Session):
    stmt = select(Client)
    result = db.execute(stmt)
    return result.scalars().all()

def create_client(db: Session, client: ClientCreate):
    db_client = Client(
            client_nome= client.client_nome,
            phone=client.phone,
            address=client.address,
            email= client.email
    )
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client
