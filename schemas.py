from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel


class ExpenseCreate(BaseModel):
    category_id: int
    amount: Decimal
    description: str | None = None
    expense_date: date


class ExpenseRead(BaseModel):
    id: int
    user_id: int
    created_at: datetime
    category_id: int
    amount: Decimal
    description: str | None = None
    expense_date: date
