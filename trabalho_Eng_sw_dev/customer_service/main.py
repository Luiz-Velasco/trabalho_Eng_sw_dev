# main.py - Customer Service
# FastAPI CRUD para entidade Customer
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from . import models, database
from .models import Customer, CustomerCreate, CustomerRead

app = FastAPI(title="Customer Service")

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
@app.post("/customers", response_model=CustomerRead)
def create_customer(customer: CustomerCreate, db: Session = Depends(get_db)):
	db_customer = db.query(Customer).filter(Customer.email == customer.email).first()
	if db_customer:
		raise HTTPException(status_code=400, detail="Email já cadastrado")
	new_customer = Customer(**customer.dict())
	db.add(new_customer)
	db.commit()
	db.refresh(new_customer)
	return new_customer

@app.get("/customers", response_model=list[CustomerRead])
def list_customers(db: Session = Depends(get_db)):
	return db.query(Customer).all()

@app.get("/customers/{id}", response_model=CustomerRead)
def get_customer(id: int, db: Session = Depends(get_db)):
	customer = db.query(Customer).filter(Customer.id == id).first()
	if not customer:
		raise HTTPException(status_code=404, detail="Cliente não encontrado")
	return customer

@app.put("/customers/{id}", response_model=CustomerRead)
def update_customer(id: int, customer: CustomerCreate, db: Session = Depends(get_db)):
	db_customer = db.query(Customer).filter(Customer.id == id).first()
	if not db_customer:
		raise HTTPException(status_code=404, detail="Cliente não encontrado")
	db_customer.name = customer.name
	db_customer.email = customer.email
	db.commit()
	db.refresh(db_customer)
	return db_customer

@app.delete("/customers/{id}")
def delete_customer(id: int, db: Session = Depends(get_db)):
	db_customer = db.query(Customer).filter(Customer.id == id).first()
	if not db_customer:
		raise HTTPException(status_code=404, detail="Cliente não encontrado")
	db.delete(db_customer)
	db.commit()
	return {"ok": True}