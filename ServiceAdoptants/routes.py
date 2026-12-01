from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Adoptant
from schemas import AdoptantOut,LoginIn

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/adoptants", response_model=list[AdoptantOut])
def get_adoptants(db: Session = Depends(get_db)):
    return db.query(Adoptant).all()

@router.get("/adoptants/{adoptant_id}", response_model=AdoptantOut)
def get_adoptant(adoptant_id: int, db: Session = Depends(get_db)):
    adoptant = db.query(Adoptant).filter(Adoptant.id == adoptant_id).first()
    if adoptant is None:
        raise HTTPException(status_code=404, detail="Adoptant introuvable")
    return adoptant

@router.post("/login", response_model=AdoptantOut)
def login(data: LoginIn, db: Session = Depends(get_db)):
    adoptant = db.query(Adoptant).filter(Adoptant.email == data.email).first()
    if adoptant is None or adoptant.mdp != data.mdp:
        raise HTTPException(status_code=401, detail="Email ou mot de passe incorrect")
    return adoptant