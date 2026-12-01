from pydantic import BaseModel, ConfigDict

class AnimalIn(BaseModel):
    nom: str
    sexe: str | None = None
    age: int | None = None
    description: str | None = None
    photo_url: str | None = None
    taille: str
    niveau_energie: str
    compatible_enfants: bool
    compatible_autres_animaux: bool
    besoin_jardin: bool
    espece: str
    nom_scientifique: str | None = None
    diet: str | None = None
    lifespan: str | None = None
    weight: str | None = None
    height: str | None = None
    color: str | None = None
    lifestyle: str | None = None
    group_behavior: str | None = None
    habitat: str | None = None

class AnimalOut(AnimalIn):
    id: int
    statut: str | None = None
    id_adoptant: int | None = None

    model_config = ConfigDict(from_attributes=True)
