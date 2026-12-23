from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from pydantic import BaseModel


load_dotenv()
client = genai.Client()

class ScannedItem(BaseModel):
    name: str
    price: int

class ScannedReceipt(BaseModel):
    items: list[ScannedItem]
    total: int

PROMPT = """
Read this restaurant receipt.

- List every dish with its name and price.
- Give all prices in whole cents, so $64.00 is 6400.
- total is the final amount paid.
- Quantities: if the receipt says Siu Mai x2  $64. Keep the quantity as one and $64 since it could be split between more than ordered quantity.
- Service charge: if there's a line for 10% Service Charge  $30. List it as a dish, manual selection spreads the extra between everyone.
- Unreadable text: part of the receipt is blurry. AI take a guess as to what the text is, this can later be verified.
"""

MODELS = ["gemini-3.8-flash", "gemini-3.5-flash"]

def scan_receipt(image_bytes, mime_type):
    for model in MODELS:
        try:
            response = client.models.generate_content(
                model=model,
                contents=[
                    types.Part.from_bytes(data=image_bytes, mime_type=mime_type),
                    PROMPT,
                ],
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=ScannedReceipt,
                ),
            )
        except errors.ServerError:
            print(model, "is busy, trying the next one")
            continue

        if response.parsed is None:
            raise ValueError("Could not read the receipt")
        print("Scanned with", model)
        return response.parsed

    raise RuntimeError("All models are busy")