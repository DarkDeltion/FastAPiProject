from fastapi import APIRouter

router = APIRouter(prefix="/test", tags=["Test"])

@router.get("/")
async def root():
    return {"hello": "world"}

@router.get("/users/{user_id}")
async def get_user(user_id: int):
    return {"user_id": user_id}

@router.get("/items/")
async def get_items(limit: int = 10, skip: int = 0):
    return {"limit": limit, "skip": skip}

@router.get("/example")
async def example():
    return {
        "name": "Alice",
        "scores": [95, 87, 92],
        "address": {"city": "Amsterdam"}
    }