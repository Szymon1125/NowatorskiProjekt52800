from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float

items = {}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return items.get(item_id, {"error": "Item not found"})

@app.post("/items/{item_id}")
def create_item(item_id: int, item: Item):
    items[item_id] = item.dict()
    return items[item_id]