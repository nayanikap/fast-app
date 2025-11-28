from fastapi import FastAPI
from routers import user

app = FastAPI(title="User Service", version="1.0.0")

app.include_router(user.router)
