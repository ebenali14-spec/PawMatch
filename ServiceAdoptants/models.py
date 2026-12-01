from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class Adoptant(Base):
    __tablename__ = "adoptants"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(50), nullable=False)
    prenom = Column(String(50), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    telephone = Column(String(20))
    mdp = Column(String(100), nullable=False)  
    adresse = Column(String(150))
    ville = Column(String(50))
    type_logement = Column(String(20), nullable=False)
    a_jardin = Column(Boolean, nullable=False, default=False)
    a_enfants = Column(Boolean, nullable=False, default=False)
    a_autres_animaux = Column(Boolean, nullable=False, default=False)
    niveau_activite = Column(String(20), nullable=False)