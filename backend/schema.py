from pydantic import BaseModel

class FinancialInput(BaseModel):
    salary: int
    savings: int
    debt: int
    goal: str
