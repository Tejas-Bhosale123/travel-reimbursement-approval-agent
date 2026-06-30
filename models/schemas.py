from typing import List, Optional, Literal
from pydantic import BaseModel, Field


# -------------------------------
# Receipt Information
# -------------------------------
class Receipt(BaseModel):
    receipt_id: str
    vendor: str
    amount: float
    date: str
    attached: bool = True


# -------------------------------
# Individual Expense
# -------------------------------
class ExpenseItem(BaseModel):
    category: Literal[
        "Hotel",
        "Flight",
        "Meal",
        "Taxi",
        "Train",
        "Bus",
        "Other",
    ]
    amount: float = Field(..., gt=0)
    description: Optional[str] = ""


# -------------------------------
# Employee Claim
# -------------------------------
class Claim(BaseModel):
    claim_id: str
    employee_id: str
    employee_name: str

    travel_start_date: str
    travel_end_date: str

    expenses: List[ExpenseItem]

    receipts: List[Receipt]

    submitted_date: str

    manager_approval: bool = False


# -------------------------------
# Policy Reference
# -------------------------------
class PolicyReference(BaseModel):
    rule: str
    section: str


# -------------------------------
# Tool Result
# -------------------------------
class ToolResult(BaseModel):
    tool_name: str
    status: str
    message: str


# -------------------------------
# Final Agent Output
# -------------------------------
class DecisionOutput(BaseModel):

    decision: Literal[
        "Approve",
        "Partially Approve",
        "Reject",
        "Manual Review",
    ]

    approved_amount: float
    rejected_amount: float
    deductions: List[str]

    missing_documents: List[str]

    policy_references: List[PolicyReference]

    confidence: float = Field(..., ge=0.0, le=1.0)

    explanation: str

    tools_used: List[ToolResult]


# -------------------------------
# API Response
# -------------------------------
class AgentResponse(BaseModel):
    success: bool
    data: DecisionOutput