from fastapi import FastAPI
from pydantic import BaseModel
from splitter import split_bill
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from fastapi import FastAPI, UploadFile, HTTPException
from scanner import scan_receipt

app = FastAPI()

class Item(BaseModel):
    name: str
    price: int
    claimed_by: list[str] = []

class Bill(BaseModel):
    items: list[Item] = Field(min_length=1)
    total: int
    friends: list[str] = Field(min_length=1)

@app.get("/")
def home():
    return FileResponse("index.html")

@app.post("/split")
def split(bill: Bill):
    items = [item.model_dump() for item in bill.items]
    return split_bill(items, bill.total, bill.friends)

@app.post("/scan")
def scan(photo: UploadFile):
    try:
        receipt = scan_receipt(photo.file.read(), photo.content_type)
    except Exception as error:
        print("Scan failed:", error)
        raise HTTPException(status_code=503, detail="Scan failed, please try again")

    return {
        "items": [
            {"name": item.name, "price": item.price, "claimed_by": []}
            for item in receipt.items
        ],
        "total": receipt.total,
    }