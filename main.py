from fastapi import FastAPI

app = FastAPI()

@app.get("/test/")
async def root():
    return {"hello": "world"}

@app.get('/test/users/{user_id}')
async def get_user(user_id: int):
    return {'user_id': user_id}

@app.get('/test/items/')
async def get_items(limit: int = 10, skip: int = 0):
    return {'limit': limit, 'skip': skip}

@app.get('/test/example')
async def example():
    return {
        'name': 'Alice',
        'scores': [95, 87, 92],
        'address': {'city': 'Amsterdam'}
    }

# Calculator 

@app.get('/calculator/plus')
async def add(a: float, b: float):
    return {'result': a + b}

@app.get('/calculator/min')
async def add(a: float, b: float):
    return {'result': a - b}

@app.get('/calculator/delen')
async def delen(a: float, b: float):
    if b == 0:
        return {'error': 'cannot devide by zero'}
    return {'result': a / b}

@app.get('/calculator/keer')
async def delen(a: float, b: float):
    return {'result': a * b}

@app.get('/test/fout')
async def fout():
    return {"hello": "test"}