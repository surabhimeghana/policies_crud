from pydantic import BaseModel
from typing import Optional


class Policy(BaseModel):
    policy_id: int
    policy_holder: str
    policy_type: str
    premium_amount: float


class PolicyUpdate(BaseModel):
    policy_holder: Optional[str] = None
    policy_type: Optional[str] = None
    premium_amount: Optional[float] = None