from pydantic import BaseModel, Field
from typing import List


class ReimbursementOutput(BaseModel):

    decision: str = Field(
        description="Approve, Partially Approve, Reject or Manual Review"
    )

    approved_amount: float

    deductions: float

    missing_documents: List[str]

    policy_reference: List[str]

    confidence: float

    reason: str