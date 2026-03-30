from fastapi import APIRouter

router = APIRouter(prefix="/calculator", tags=["Calculator"])

@router.get("/plus")
async def add(a: float, b: float):
    return {"result": a + b}

@router.get("/min")
async def subtract(a: float, b: float):
    return {"result": a - b}

@router.get("/delen")
async def delen(a: float, b: float):
    if b == 0:
        return {"error": "cannot divide by zero"}
    return {"result": a / b}

@router.get("/keer")
async def keer(a: float, b: float):
    return {"result": a * b}