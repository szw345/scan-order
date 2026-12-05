import scan_order.dal as dal
from scan_order.models import Dish

from scan_order import app


def test_get_menu_returns_dishes(db):
    with dal.SessionLocal() as session:
        dishes = [
            Dish(name="辣椒炒牛肉", price=30, category="主食"),
            Dish(name="卤鸭腿", price=6, category="小吃"),
            Dish(name="橙汁", price=3, category="饮料")
        ]
        session.add_all(dishes)
        session.commit()

    resp = db.get("/menu")

    assert resp.status_code == 200
    data = resp.json()
    assert len(data) == 3
    names = [d["name"] for d in data]  # 3. 把每道菜的名字收集起来
    assert "辣椒炒牛肉" in names


def test_create_order_success(db):
    with dal.SessionLocal() as session:
        dishes = [
            Dish(name="红烧肉", price=26, category="主食"),
            Dish(name="鸭脖", price=6, category="小吃"),
            Dish(name="雪碧", price=3, category="饮料")
        ]
        session.add_all(dishes)
        session.commit()
    resp = db.post("/orders",
                   json={
                       "table_number": 3,
                       "is_packaged": False,
                       "items": [
                           {"dish_id": 1, "quantity": 1, "note": "加辣"},
                           {"dish_id": 2, "quantity": 2, "note": ""}
                       ]
                   }

                   )
    assert resp.status_code == 200
    assert resp.json()["order_id"] == 1
    assert resp.json()["total_price"] == 38.00


def test_create_order_unknown_dish_rejected(db):
    resp = db.post("/orders",
                   json={
                       "table_number": 3,
                       "is_packaged": False,
                       "items": [
                           {"dish_id": 999, "quantity": 1, "note": "加辣"}
                       ]
                   })

    assert resp.status_code == 400
    assert "菜品不存在" in resp.json()["detail"]
