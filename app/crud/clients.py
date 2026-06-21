from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from app.models.Client import Client
from app.schemas.clients import ClientCreate, ClientUpdate, ClientDelete
from datetime import date


def get_all_clients(db: Session):
    stmt = select(Client).order_by(Client.sk_cliente)
    result = db.execute(stmt)
    print("result carregado")
    return result.scalars().all()


def get_client_by_id(db: Session, data: Client):
    stmt = select(Client).where(Client.sk_cliente == data.sk_cliente)
    result = db.execute(stmt)
    print("result carregado")
    return result.scalar_one_or_none()


def create_client(db: Session, client: ClientCreate):
    db_client = Client(
        cliente_nome=client.cliente_nome,
        phone=client.phone,
        address=client.address,
        email=client.email,
        data_criacao=str(date.today()),
    )
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    result = (
        select(Client)
        .where(Client.sk_cliente == db_client.sk_cliente)
        .order_by(db_client.sk_cliente)
    )
    return result


def update_client(db: Session, client: ClientUpdate):
    stmt = (
        update(Client)
        .where(Client.sk_cliente == client.sk_cliente)
        .values(
            cliente_nome=client.cliente_nome,
            phone=client.phone,
            email=client.email,
            address=client.address,
        )
    )
    db.execute(stmt)
    db.commit()
    db.refresh(Client)
    result = (
        select(Client)
        .where(Client.sk_cliente == client.sk_cliente)
        .order_by(client.sk_cliente)
    )
    return result


def delete_client(db: Session, client: ClientDelete):
    stmt = delete(Client).where(Client.sk_cliente == client.sk_cliente)
    db.execute(stmt)
    db.commit()
    db.refresh(Client)
    result = f"CLiente excluido com sucesso"
    return result
