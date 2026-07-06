from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.ticket import Ticket
from app.models.user import User
from app.auth.oauth2 import get_current_user

from app.database import get_db
from app.schemas.ticket import TicketCreate, TicketResponse
from app.services.ticket_service import (
    create_ticket,
    get_tickets,
    get_ticket,
    update_ticket,
    delete_ticket,
    assign_ticket,
    change_ticket_status,
    search_tickets,
    filter_tickets,
    get_customer_tickets,
    get_tickets_paginated
)

router = APIRouter(prefix="/tickets", tags=["Tickets"])


@router.post("/", response_model=TicketResponse)
def add_ticket(
    ticket: TicketCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "Customer":
        raise HTTPException(
            status_code=403,
            detail="Only customers can create tickets"
        )

    return create_ticket(db, ticket)


@router.get("/", response_model=list[TicketResponse])
def all_tickets(db: Session = Depends(get_db)):
    return get_tickets(db)


@router.get("/{ticket_id}", response_model=TicketResponse)
def one_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = get_ticket(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@router.put("/{ticket_id}", response_model=TicketResponse)
def edit_ticket(ticket_id: int, ticket: TicketCreate, db: Session = Depends(get_db)):
    updated = update_ticket(db, ticket_id, ticket)
    if not updated:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return updated


@router.delete("/{ticket_id}")
def remove_ticket(ticket_id: int, db: Session = Depends(get_db)):
    deleted = delete_ticket(db, ticket_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return {"message": "Ticket deleted successfully"}

@router.post("/{ticket_id}/assign/{agent_id}")
def assign(ticket_id: int, agent_id: int, db: Session = Depends(get_db)):
    ticket = assign_ticket(db, ticket_id, agent_id)

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return {
        "message": "Ticket assigned successfully",
        "ticket": ticket
    }
    
@router.get("/agents/{agent_id}")
def get_agent_tickets(agent_id: int, db: Session = Depends(get_db)):
    tickets = db.query(Ticket).filter(
        Ticket.assigned_agent_id == agent_id
    ).all()

    return tickets    

@router.put("/{ticket_id}/status/{agent_id}")
def update_ticket_status(
    ticket_id: int,
    agent_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    return change_ticket_status(db, ticket_id, agent_id, status)

@router.get("/search/")
def search_ticket(title: str, db: Session = Depends(get_db)):
    return search_tickets(db, title)

@router.get("/filter/")
def filter_ticket(
    priority: str = None,
    status: str = None,
    db: Session = Depends(get_db)
):
    return filter_tickets(db, priority, status)

@router.get("/customer/{customer_id}")
def customer_tickets(
    customer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role == "Customer":
        customer = db.query(User).filter(User.id == current_user.id).first()

        if customer.id != customer_id:
            raise HTTPException(
                status_code=403,
                detail="You can only view your own tickets"
            )

    return get_customer_tickets(db, customer_id)

@router.get("/pagination/")
def pagination(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return get_tickets_paginated(db, page, limit)