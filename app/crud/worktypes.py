from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from app.models.WorkType import Worktype
from app.schemas.worktype import (
    WorkTypeCreate,
    WorkTypeDelete,
    WorkTypeUpdate,
)


def get_all_worktypes(db: Session):
    stmt = select(Worktype)
    result = db.execute(stmt)
    print("result carregado")
    return result.scalars().all()


def get_worktype_by_id(db: Session, data: WorkTypeDelete):
    stmt = select(Worktype).where(Worktype.sk_servico == data.sk_servico)
    result = db.execute(stmt)
    print("result carregado")
    return result.scalar_one()


def create_worktype(db: Session, worktype: WorkTypeCreate):
    db_worktype = Worktype(
        servico_descricao=worktype.servico_descricao,
        valor_padrao=worktype.valor_padrao,
    )
    db.add(db_worktype)
    db.commit()
    db.refresh(db_worktype)
    result = select(Worktype).where(Worktype.sk_servico == db_worktype.sk_servico)
    return db_worktype


def update_worktype(db: Session, worktype: WorkTypeUpdate):
    db_worktype = Worktype(
        servico_descricao=worktype.servico_descricao,
        valor_padrao=worktype.valor_padrao,
    )
    stmt = (
        update(Worktype)
        .where(Worktype.sk_servico == worktype.sk_servico)
        .values(
            servico_descricao=db_worktype.servico_descricao,
            valor_padrao=db_worktype.valor_padrao,
        )
    )
    db.execute(stmt)
    db.commit()
    db.refresh(db_worktype)
    
    return db_worktype


def delete_worktype(db: Session, worktype: WorkTypeDelete):
    db_worktype = Worktype( sk_servico=worktype.sk_servico)
    stmt = delete(Worktype).where(Worktype.sk_servico == worktype.sk_servico)
    db.execute(stmt)
    db.commit()
    db.refresh(db_worktype)
    result = f"worktypee excluido com sucesso"
    return db_worktype
