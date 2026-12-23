# Bill Buddy

## What it does
Bill Buddy takes in a photo of a receipt, allows the user to put in names of the people in the party, and assign these people with what they had. It then calculates how much each person owes. Though initially it was intended for splitting restaurant bills, it oculd work for any receipt and for any reason for splitting payment. 
<p align="center">
  <img src="https://github.com/user-attachments/assets/70c10763-c067-4062-891f-090da3da971c" width="360" height="450" alt="Bill Buddy default page">
  <img src="https://github.com/user-attachments/assets/79a5fadb-b276-44bb-83e5-9c864ff2f7e5" width=width="300" height="450" alt="After upload and calculation">
</p>


## Why I built it

Over the summer, the more my group of mates went out for a meal together, we agreed it would be easier to have one person pay the entire bill, and figure out the sum later. The problem with this was finding out how much each person owed the payer was annoyingly tedious, and ended up with people falling into debts the longer calculations were delayed. Especially when ordering dim sum or hot pot, when all dishes were shared, costs of tea and drinks were typically summed together on receipts, and the split was between 13 people, the math problem just became frustrating. This became a personal project for me to help calculate this more easily, as I love to share dishes, and procrastinate on slow math.

## Features
- Scans a receipt photo with Gemini, with a fallback model
- Lets any number of people share one dish
- Splits service charge by what each person ordered
- Lets you correct scanned names and prices

## Run it
```
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```
Create a `.env` file containing `GEMINI_API_KEY=your-key`, then:
```
python -m uvicorn main:app --reload
```
Open http://127.0.0.1:8000. Run the tests with `python -m pytest`.

## Next steps
- transferring from a website to something more phone friendly
- saving logs of previous receipts and debts
- proper integration with transfers to simplify the process
