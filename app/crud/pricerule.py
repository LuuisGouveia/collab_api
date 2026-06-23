from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from app.models.PriceRule import PriceRule
from app.schemas.pricerule import (
    PriceRuleCreate,
    PriceRuleDelete,
    PriceRuleUpdate,
)


def get_all_price_rules(db: Session):
    stmt = select(PriceRule)
    result = db.execute(stmt)
    print(f"result carregado {result}")
    return result.scalars().all()


def get_price_rule_by_id(db: Session, data: PriceRuleDelete):
    stmt = select(PriceRule).where(PriceRule.id == data.id)
    result = db.execute(stmt)
    print(f"result carregado {result}")
    return result.scalar_one()


def create_price_rule(db: Session, data: PriceRuleCreate):
    db_PriceRule = PriceRule(
        servico_descricao=data.servico_descricao,
        valor=data.valor,
        cliente_nome=data.cliente_nome,
        sk_cliente=data.sk_cliente,
        sk_servico=data.sk_servico,
    )
    db.add(db_PriceRule)
    db.commit()
    db.refresh(db_PriceRule)
    result = select(PriceRule).where(PriceRule.id == db_PriceRule.id)
    print(f"result carregado {result}")
    return result


def update_price_rule(db: Session, data: PriceRuleUpdate):
    db_PriceRule = PriceRule(
        servico_descricao=data.servico_descricao,
        valor=data.valor,
        cliente_nome=data.cliente_nome,
        sk_cliente=data.sk_cliente,
        sk_servico=data.sk_servico,
    )
    
    stmt = (
        update(PriceRule)
        .where(PriceRule.id == db_PriceRule.id)
        .values(
            servico_descricao=db_PriceRule.servico_descricao,
            valor=db_PriceRule.valor,
            cliente_nome=db_PriceRule.cliente_nome,
            sk_cliente=db_PriceRule.sk_cliente,
            sk_servico=db_PriceRule.sk_servico,
        )
    )
    db.execute(stmt)
    db.commit()
    db.refresh(db_PriceRule)
    result = select(PriceRule).where(PriceRule.id == data.id)
    print(f"result carregado {result}")
    return result


def delete_price_rule(db: Session, data: PriceRuleDelete):
    stmt = delete(PriceRule).where(PriceRule.id == data.id)
    db.execute(stmt)
    db.commit()
    db.refresh(PriceRule)
    result = f"Preço personalizado excluido com sucesso"
    return result
