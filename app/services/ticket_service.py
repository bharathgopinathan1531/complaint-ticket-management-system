from sqlalchemy.orm import Session
from app.models.ticket import Ticket
from sqlalchemy import or_

from fastapi import HTTPException
from app.models.user import User

def create_ticket(db: Session, ticket):
    db_ticket = Ticket(**ticket.dict())
    db.add(db_ticket)
    db.commit()
    db.refresh(db_ticket)
    return db_ticket

def get_tickets(db: Session):
    return db.query(Ticket).all()

def get_ticket(db: Session, ticket_id: int):
    return db.query(Ticket).filter(Ticket.id == ticket_id).first()

def update_ticket(db: Session, ticket_id: int, ticket):
    db_ticket = get_ticket(db, ticket_id)
    if not db_ticket:
        return None
    
    if db_ticket.status == "Closed":
        raise HTTPException(
        status_code=400,
        detail="Closed tickets cannot be updated"
    )

    for key, value in ticket.dict().items():
        setattr(db_ticket, key, value)

    db.commit()
    db.refresh(db_ticket)
    return db_ticket

def delete_ticket(db: Session, ticket_id: int):
    db_ticket = get_ticket(db, ticket_id)

    if not db_ticket:
        return None

    db.delete(db_ticket)
    db.commit()
    return True

def assign_ticket(db, ticket_id: int, agent_id: int):

    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if not ticket:
        raise HTTPException(404, "Ticket not found")

    agent = db.query(User).filter(User.id == agent_id).first()

    if not agent:
        raise HTTPException(404, "Agent not found")

    if agent.role != "Support Agent":
        raise HTTPException(400, "User is not a Support Agent")

    ticket.assigned_agent_id = agent_id

    db.commit()
    db.refresh(ticket)

    return ticket


def get_agent_tickets(db, agent_id: int):

    return db.query(Ticket).filter(
        Ticket.assigned_agent_id == agent_id
    ).all()
    
def change_ticket_status(db: Session, ticket_id: int, agent_id: int, status: str):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    if ticket.assigned_agent_id != agent_id:
        raise HTTPException(
            status_code=403,
            detail="Only the assigned agent can change the ticket status"
        )

    ticket.status = status
    db.commit()
    db.refresh(ticket)
    return ticket    

def search_tickets(db: Session, title: str):
    return (
        db.query(Ticket)
        .filter(Ticket.title.ilike(f"%{title}%"))
        .all()
    )
    
def filter_tickets(db: Session, priority: str = None, status: str = None):
    query = db.query(Ticket)

    if priority:
        query = query.filter(Ticket.priority == priority)

    if status:
        query = query.filter(Ticket.status == status)

    return query.all()    

def get_customer_tickets(db: Session, customer_id: int):
    return db.query(Ticket).filter(Ticket.customer_id == customer_id).all()

def get_tickets_paginated(db: Session, page: int = 1, limit: int = 10):
    offset = (page - 1) * limit
    return db.query(Ticket).offset(offset).limit(limit).all()