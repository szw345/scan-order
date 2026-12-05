from fastapi import FastAPI
from .router import router
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.include_router(router)
app.mount("/", StaticFiles(directory="static", html=True), name="static")