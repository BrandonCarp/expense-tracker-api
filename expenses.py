from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from db import get_db
from models import Expense
from schemas import ExpenseRead
from auth import get_current_user_id

router = APIRouter(prefix="/expenses")


@router.get("", tags=["expenses"], response_model=list[ExpenseRead])
def get_expense(db: Annotated[Session, Depends(get_db)], user_id: Annotated[Session, Depends(get_current_user_id)]):
    return db.scalars(select(Expense).where(user_id == 1)).all()


