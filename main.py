from fastapi import FastAPI
from pydantic import BaseModel
from splitter import split_bill
from fastapi.responses import FileResponse

app = FastAPI()

class Item(BaseModel):
    name: str
    price: int
    claimed_by: list[str] = []

class Bill(BaseModel):
    items: list[Item]
    total: int
    friends: list[str]

@app.get("/")
def home():
    return FileResponse("index.html")

@app.post("/split")
def split(bill: Bill):
    items = [item.model_dump() for item in bill.items]
    return split_bill(items, bill.total, bill.friends)