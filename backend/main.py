from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from datetime import date
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend to talk
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temporary storage (later DynamoDB)
expenses = []

# -------- MODEL --------
class Expense(BaseModel):
    amount: float
    category: str
    date: date
    notes: str

# -------- ADD EXPENSE --------
@app.post("/add-expense")
def add_expense(expense: Expense):
    expenses.append(expense)
    return {"message": "Expense added"}

# -------- GET EXPENSES --------
@app.get("/expenses")
def get_expenses():
    return expenses

# -------- UPLOAD RECEIPT (MOCK) --------
@app.post("/upload-receipt")
async def upload_receipt(file: UploadFile = File(...)):
    # For now just simulate AI extraction
    return {
        "message": "Receipt uploaded",
        "extracted_data": {
            "amount": 250,
            "merchant": "Demo Store",
            "date": "2026-02-21"
        }
    }

@app.get("/")
def root():
    return {"status": "API running"}