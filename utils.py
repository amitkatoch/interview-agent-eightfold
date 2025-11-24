import os
from pydantic import BaseModel
from typing import Optional

class SessionState(BaseModel):
    role: Optional[str] = None
    level: Optional[str] = None
    question_id: Optional[str] = None
    conversation_id: Optional[str] = None

def load_role_path(role_name: str) -> str:
    base = os.path.join(os.getcwd(), "roles")
    mapping = {
        "Software Engineer": "software_engineer.json",
        "ML Intern": "ml_intern.json",
        "Sales": "sales.json"
    }
    fname = mapping.get(role_name)
    if not fname:
        raise ValueError("Unknown role")
    return os.path.join(base, fname)
