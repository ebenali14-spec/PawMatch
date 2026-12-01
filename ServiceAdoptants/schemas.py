from pydantic import BaseModel, ConfigDict

class AdoptantOut(BaseModel):
    id: int
    nom: str
    prenom: str
    email: str
    telephone: str | None = None
    adresse: str | None = None
    ville: str | None = None
    #mdp: str 
    type_logement: str
    a_jardin: bool
    a_enfants: bool
    a_autres_animaux: bool
    niveau_activite: str

    model_config = ConfigDict(from_attributes=True)
    
class LoginIn(BaseModel):
    email: str
    mdp: str