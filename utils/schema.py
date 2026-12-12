from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict

class ExpenseCreate(BaseModel):
    description: str
    expense: int= Field(description="Expense amount", gt=0)

class ExpenseResponse(ExpenseCreate):
    id : int
    # created_at: datetime

    class Config:
        from_attributes= True