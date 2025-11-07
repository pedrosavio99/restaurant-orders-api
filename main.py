from fastapi import FastAPI, HTTPException, Header

app = FastAPI(
    title="Restaurant Orders API",
    version="1.0.0",
    description="API para gerenciar pedidos de restaurante. Desenvolvida com abordagem API First (OpenAPI)."
)

orders = [
    {"id": 1, "item": "Pizza", "quantity": 2},
    {"id": 2, "item": "Burger", "quantity": 1}
]

API_KEY = "SECRET_KEY_123"


@app.get("/orders")
def get_orders(x_api_key: str = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return orders


@app.get("/orders/{order_id}")
def get_order(order_id: int, x_api_key: str = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    for order in orders:
        if order["id"] == order_id:
            return order
    raise HTTPException(status_code=404, detail="Order not found")


@app.post("/orders", status_code=201)
def create_order(order: dict, x_api_key: str = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    new_order = {
        "id": len(orders) + 1,
        "item": order.get("item"),
        "quantity": order.get("quantity")
    }
    orders.append(new_order)
    return new_order
