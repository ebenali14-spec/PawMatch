from database import SessionLocal, Base, engine
import models
from models import Adoptant

Base.metadata.create_all(bind=engine)
db = SessionLocal()

if db.query(Adoptant).count() == 0:
    db.add(Adoptant(
        nom="Ben Ali", prenom="Sami", email="x@gmail.com",
        mdp="123",  
        telephone="+216 20 123 456", adresse="12 Rue des Jasmins", ville="Ariana",
        type_logement="maison", a_jardin=True, a_enfants=True,
        a_autres_animaux=False, niveau_activite="actif"
    ))
    db.commit()
db.close()

