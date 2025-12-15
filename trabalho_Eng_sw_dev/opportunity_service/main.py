# main.py - Opportunity Service
# FastAPI CRUD para entidade Opportunity
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from . import models, database
from .models import Opportunity, OpportunityCreate, OpportunityRead

app = FastAPI(title="Opportunity Service")

# Dependência para obter sessão do banco
def get_db():
	db = database.SessionLocal()
	try:
		yield db
	finally:
		db.close()

# Inicializa o banco ao iniciar
@app.on_event("startup")
def on_startup():
	database.init_db()

# CRUD
@app.post("/opportunities", response_model=OpportunityRead)
def create_opportunity(opportunity: OpportunityCreate, db: Session = Depends(get_db)):
	new_opp = Opportunity(**opportunity.dict())
	db.add(new_opp)
	db.commit()
	db.refresh(new_opp)
	return new_opp

@app.get("/opportunities", response_model=list[OpportunityRead])
def list_opportunities(db: Session = Depends(get_db)):
	return db.query(Opportunity).all()

@app.get("/opportunities/{id}", response_model=OpportunityRead)
def get_opportunity(id: int, db: Session = Depends(get_db)):
	opp = db.query(Opportunity).filter(Opportunity.id == id).first()
	if not opp:
		raise HTTPException(status_code=404, detail="Oportunidade não encontrada")
	return opp

@app.put("/opportunities/{id}", response_model=OpportunityRead)
def update_opportunity(id: int, opportunity: OpportunityCreate, db: Session = Depends(get_db)):
	db_opp = db.query(Opportunity).filter(Opportunity.id == id).first()
	if not db_opp:
		raise HTTPException(status_code=404, detail="Oportunidade não encontrada")
	db_opp.title = opportunity.title
	db_opp.value = opportunity.value
	db_opp.status = opportunity.status
	db_opp.customer_id = opportunity.customer_id
	db.commit()
	db.refresh(db_opp)
	return db_opp

@app.delete("/opportunities/{id}")
def delete_opportunity(id: int, db: Session = Depends(get_db)):
	db_opp = db.query(Opportunity).filter(Opportunity.id == id).first()
	if not db_opp:
		raise HTTPException(status_code=404, detail="Oportunidade não encontrada")
	db.delete(db_opp)
	db.commit()
	return {"ok": True}