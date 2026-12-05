from .database import engine, SessionLocal
from .models import Dish, Order, OrderItem


def get_all_dishes() -> list[Dish]:
    with SessionLocal() as session:
        return session.query(Dish).all()


def get_dish_by_id(dish_id: int) -> Dish | None:
    with SessionLocal() as session:
        return session.query(Dish).filter(Dish.id == dish_id).first()


def create_order(table_number, is_packaged, total_price, items) -> Order:
    with SessionLocal() as session:
        order = Order(table_number=table_number, is_packaged=is_packaged,
                      total_price=total_price)
        session.add(order)
        session.flush()
        for item in items:
            session.add(OrderItem(
                order_id=order.id,
                dish_id=item["dish_id"],
                dish_name=item["dish_name"],
                quantity=item["quantity"],
                unit_price=item["unit_price"],
                note=item["note"]
            ))
        session.commit()
    return order





