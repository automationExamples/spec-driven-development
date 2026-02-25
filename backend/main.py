from typing import Optional
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

import crud
from schemas import ExpenseCreate, ExpenseUpdate, ExpenseResponse, SummaryResponse

app = FastAPI(title="Expense Tracker API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/expenses/summary", response_model=SummaryResponse)
def get_summary():
    return crud.get_summary()


@app.get("/expenses", response_model=list[ExpenseResponse])
def list_expenses(
    category: Optional[str] = Query(None, description="Filter by category"),
    search: Optional[str] = Query(None, description="Search in description"),
):
    return crud.get_expenses(category=category, search=search)


@app.post("/expenses", response_model=ExpenseResponse, status_code=201)
def create_expense(expense_in: ExpenseCreate):
    return crud.create_expense(expense_in)


@app.get("/expenses/{expense_id}", response_model=ExpenseResponse)
def get_expense(expense_id: int):
    expense = crud.get_expense(expense_id)
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense


@app.patch("/expenses/{expense_id}", response_model=ExpenseResponse)
def update_expense(expense_id: int, expense_in: ExpenseUpdate):
    expense = crud.update_expense(expense_id, expense_in)
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense


@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    deleted = crud.delete_expense(expense_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Expense not found")

