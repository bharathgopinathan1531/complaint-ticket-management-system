from pydantic import BaseModel

class TicketCreate(BaseModel):
    customer_id: int
    title: str
    description: str
    priority: str
    category: str
    status: str = "Open"

class TicketResponse(TicketCreate):
    id: int
    assigned_agent_id: int | None = None

    class Config:
        from_attributes = True