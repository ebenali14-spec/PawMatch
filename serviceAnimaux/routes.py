from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Animal
from schemas import AnimalIn, AnimalOut

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/animaux", response_model=list[AnimalOut])
def get_animaux(db: Session = Depends(get_db)):
    return db.query(Animal).all()

@router.get("/animaux/{animal_id}", response_model=AnimalOut)
def get_animal(animal_id: int, db: Session = Depends(get_db)):
    animal = db.query(Animal).filter(Animal.id == animal_id).first()
    if animal is None:
        raise HTTPException(status_code=404, detail="Animal introuvable")
    return animal

@router.post("/animaux", response_model=AnimalOut, status_code=201)
def add_animal(data: AnimalIn, db: Session = Depends(get_db)):
    animal = Animal(**data.model_dump())
    db.add(animal)
    db.commit()
    db.refresh(animal)
    return animal

@router.put("/animaux/{animal_id}/adopter/{id_adoptant}", response_model=AnimalOut)
def adopter_animal(animal_id: int, id_adoptant: int, db: Session = Depends(get_db)):
    animal = db.query(Animal).filter(Animal.id == animal_id).first()
    if animal is None:
        raise HTTPException(status_code=404, detail="Animal introuvable")
    if animal.statut != "disponible":
        raise HTTPException(status_code=400, detail="Animal deja adopte")
    animal.statut = "adopte"
    animal.id_adoptant = id_adoptant
    db.commit()
    db.refresh(animal)
    return animal

@router.get("/animaux/adoptant/{id_adoptant}", response_model=list[AnimalOut])
def animaux_adoptant(id_adoptant: int, db: Session = Depends(get_db)):
    return db.query(Animal).filter(Animal.id_adoptant == id_adoptant).all()