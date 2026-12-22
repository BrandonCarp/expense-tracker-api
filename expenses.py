from fastapi import APIRouter

router = APIRouter(prefix="/expenses")


@router.get("", tags=["expenses"])
def get_expense():
    return []
