from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class InsufficientStockError(Exception):
    def __init__(self, product_id: int, available: int):
        self.product_id = product_id
        self.available = available


app = FastAPI()


@app.exception_handler(InsufficientStockError)
async def insufficient_stock_handler(request: Request, exc: InsufficientStockError):
    return JSONResponse(
        status_code=409,
        content={
            "error": "insufficient_stock",
            "product_id": exc.product_id,
            "available": exc.available,
            "path": request.url.path,
        },
    )


@app.post("/orders/{product_id}")
def create_order(product_id: int, requested: int):
    available = 2
    if requested > available:
        raise InsufficientStockError(product_id=product_id, available=available)
    return {"status": "reserved"}