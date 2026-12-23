from dotenv import load_dotenv
from google import genai
from google.genai import types
from scanner import ScannedReceipt

load_dotenv()
client = genai.Client()

def scan_receipt(image_bytes, mime_type):
    response = client.models.generate_content(
        model="gemini-3.8-flash",  # use the name that worked in check_key.py
        contents=[
            types.Part.from_bytes(data=image_bytes, mime_type=mime_type),
            PROMPT,
        ],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=ScannedReceipt,
        ),
    )
    if response.parsed is None:
        raise ValueError("Could not read the receipt")
    return response.parsed
