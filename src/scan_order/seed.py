from .database import SessionLocal
from .models import Dish

dishes = [
    Dish(name="辣椒炒肉", price=20, category="主食"),
    Dish(name="糖醋里脊", price=18, category="主食"),
    Dish(name="清炒西兰花", price=10, category="主食"),
    Dish(name="牛肉饼", price=5, category="小吃"),
    Dish(name="卤鸡腿", price=6, category="小吃"),
    Dish(name="冰镇酸梅汤", price=3, category="饮料"),
    Dish(name="冰镇可乐", price=3, category="饮料")
]

with SessionLocal() as session:
    session.add_all(dishes)
    session.commit()







