from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.pricerule import (
    PriceRuleResponse,
    PriceRuleCreate,
    PriceRuleUpdate,
    PriceRuleDelete,
)
from app.crud.pricerule import (
    get_all_price_rules,
    create_price_rule,
    update_price_rule,
    delete_price_rule,
    get_price_rule_by_id,
)

router = APIRouter()

# GET


@router.get("/price-rules/", response_model=list[PriceRuleResponse])
def show_all_price_rules(db: Session = Depends(get_db)):
    return get_all_price_rules(db=db)


# POST


@router.post("/price-rules/search", response_model=PriceRuleResponse)
def search_price_rule(data: PriceRuleDelete, db: Session = Depends(get_db)):
    return get_price_rule_by_id(db=db, data=data)


@router.post("/price-rules/create", response_model=PriceRuleResponse)
def create_price_rule_endpoint(data: PriceRuleCreate, db: Session = Depends(get_db)):
    result = create_price_rule(db=db, data=data)
    return result


@router.post("/price-rules/update", response_model=PriceRuleResponse)
def update_price_rule_endpoint(data: PriceRuleUpdate, db: Session = Depends(get_db)):
    result = update_price_rule(db=db, data=data)
    return result


@router.post("/price-rules/delete", response_model=PriceRuleResponse)
def delete_price_rule_endpoint(data: PriceRuleDelete, db: Session = Depends(get_db)):
    result = delete_price_rule(db=db, data=data)
    return result
