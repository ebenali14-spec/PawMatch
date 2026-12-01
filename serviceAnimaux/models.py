from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class Animal(Base):
    __tablename__ = "animal"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, nullable=False)
    sexe = Column(String)
    age = Column(Integer)
    description = Column(String)
    photo_url = Column(String)
    statut = Column(String, default="disponible")
    taille = Column(String)
    niveau_energie = Column(String)
    compatible_enfants = Column(Boolean)
    compatible_autres_animaux = Column(Boolean)
    besoin_jardin = Column(Boolean)
    espece = Column(String, nullable=False)
    nom_scientifique = Column(String)
    diet = Column(String)
    lifespan = Column(String)
    weight = Column(String)
    height = Column(String)
    color = Column(String)
    lifestyle = Column(String)
    group_behavior = Column(String)
    habitat = Column(String)
    id_adoptant = Column(Integer, nullable=True)