
# models.py - Opportunity Service
# Modelos SQLAlchemy e Pydantic para Opportunity
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import declarative_base
from pydantic import BaseModel

# Base do SQLAlchemy
Base = declarative_base()

# Modelo ORM
class Opportunity(Base):
	__tablename__ = "opportunities"
	id = Column(Integer, primary_key=True, index=True)
	title = Column(String, nullable=False)
	value = Column(Float, nullable=False)
	status = Column(String, nullable=False)
	customer_id = Column(Integer, nullable=False)

# Schemas Pydantic
class OpportunityCreate(BaseModel):
	title: str
	value: float
	status: str
	customer_id: int

class OpportunityRead(BaseModel):
	id: int
	title: str
	value: float
	status: str
	customer_id: int

	class Config:
		orm_mode = True
