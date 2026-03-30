from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from endpoints import test_routes, calculator_routes, account_routes

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*", "null"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

app.include_router(test_routes.router)
app.include_router(calculator_routes.router)
app.include_router(account_routes.router)