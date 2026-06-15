from pydantic import BaseModel

# =========================================================
# LOGIN
# =========================================================

class LoginSchema(BaseModel):
    email: str
    password: str

# =========================================================
# USER
# =========================================================

class UserSchema(BaseModel):
    name: str
    email: str
    role: int
    password: str

# =========================================================
# TICKET
# =========================================================

class TicketSchema(BaseModel):
    title: str
    description: str
    status: str
