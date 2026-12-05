from fastapi import APIRouter, HTTPException
from .service import get_menu, process_order
from .models import OrderIn, Order

router = APIRouter()


@router.get("/menu")
def menu() -> list[dict]:
    return get_menu()


@router.post("/orders")
def place_order(order_in: OrderIn) -> dict:
    ok, status_code, result = process_order(order_in)
    if not ok:
        raise HTTPException(status_code=status_code, detail=result)
    if isinstance(result, Order):
        return {"order_id": result.id, "total_price": float(result.total_price), "msg": "下单成功"}
