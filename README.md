# 扫码点单学习（极简）Demo
“这是一个学生由于要学习后端从而产生的一个扫码点单Demo，现已经部署到公网http://8.138.36.91:8000/ (访问不了或许是服务器欠费了)”


## 功能清单
1.扫码桌号对应二维码后进入页面后可以查看菜单，有几大分类，主食·小吃·饮料
2.添加菜品到自己的购物篮，每道菜可以加备注
3.提交订单后，跳出成功页面，显示桌号及其总价格


## 技术栈
|部件|技术|
|:---:|:---:|
|后端|FastAPI|
|数据库|SQLite + SQLAlchemy|
|迁移|Alembic|
|测试|pytest|
|前端|HTML + CSS + 原生JavaScript|
|二维码|qrcode|


## 项目结构(只展示重要部分)
```
 
├──scr/
|  └─scan_order/
|     │  dal.py
|     │  database.py
|     │  models.py
|     │  router.py
|     │  seed.py
|     │  service.py
|     │  __init__.py
|     │     
|     └─__pycache__/
|       
├──alembic/
|      ├──env.py 
|      ├──README
|      ├──script.py.mako
|      |
|      ├─versions/
│      │        ├──1a0198d8be9f_create_tables.py
│      │        └─__pycache__/
|      | 
│      └─__pycache__/
│           
├──static/
|        ├──app.js
|        ├──index.html
|        ├──qr_table3.png
|        └─qr_table4.png
|
├──tests/
|       ├──test_api.py
|       ├──conftest.py
|       └─__pycache__/
└─README.md
```

## 快速开始
1. 环境要求：git + uv（安装见 astral.sh/uv）
 
2. 拿代码：终端运行
```

git clone https://github.com/szw345/scan-order.git 
cd scan-order

```
3. 装依赖：
```
uv sync
```
4. 建库：
```
 uv run alembic upgrade head
```
5. 往数据库添加数据：
```
uv run python -m scan_order.seed
```
6. 启动服务器：
```
uv run uvicorn scan_order:app --reload
```
7. 访问页面
<br>
点单页：
http://127.0.0.1:8000/
<br>
接口文档：
http://127.0.0.1:8000/docs

## 运行测试：
```
uv run pytest -v
```
预期输出：3 passed

 
















