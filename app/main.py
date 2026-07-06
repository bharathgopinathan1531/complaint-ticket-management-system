from fastapi import FastAPI

from app.database import Base, engine
from app.routes.auth import router as auth_router
from app.models.user import User
from app.models.customer import Customer
from app.routes.customers import router as customer_router
from app.models.ticket import Ticket
from app.routes import tickets

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Complaint & Ticket Management System")

app.include_router(auth_router)

app.include_router(customer_router)

app.include_router(tickets.router)


@app.get("/")
def home():
    return {"message": "Complaint & Ticket Management API"}