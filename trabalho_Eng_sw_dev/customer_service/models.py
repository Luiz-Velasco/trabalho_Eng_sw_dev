
# models.py - Customer Service
# Modelos SQLAlchemy e Pydantic para Customer
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base
from pydantic import BaseModel, EmailStr

# Base do SQLAlchemy
Base = declarative_base()

# Modelo ORM
class Customer(Base):
	__tablename__ = "customers"
	id = Column(Integer, primary_key=True, index=True)
	name = Column(String, nullable=False)
	email = Column(String, unique=True, nullable=False)

# Schemas Pydantic
class CustomerCreate(BaseModel):
	name: str
	email: EmailStr

class CustomerRead(BaseModel):
	id: int
	name: str
	email: EmailStr

	class Config:
		orm_mode = True
