from .dal import get_all_dishes, get_dish_by_id, create_order
from .models import OrderIn, Order


def get_menu() -> list[dict]:
    dishes = get_all_dishes()
    menu = []
    for d in dishes:
        item = {"id": d.id, "name": d.name, "price": float(d.price), "category": d.category}
        menu.append(item)
    return menu


def process_order(order_in: OrderIn) -> tuple[bool, int, Order | str]:
    items = []
    total_price = 0

    for item in order_in.items:
        dish = get_dish_by_id(item.dish_id)
        if dish is None:
            return False, 400, f"菜品不存在: id={item.dish_id}"
        items.append({
            "dish_id": item.dish_id,
            "dish_name": dish.name,
            "quantity": item.quantity,
            "unit_price": dish.price,
            "note": item.note
        })
        total_price += dish.price * item.quantity

    order = create_order(
        table_number=order_in.table_number,
        is_packaged=order_in.is_packaged,
        total_price=total_price,
        items=items
    )
    return True, 200, order
