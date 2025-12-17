from pydantic import BaseModel, ConfigDict
from typing import Optional
from .person import PersonBase

# TODO Étape 2: hériter de PersonBase au lieu de BaseModel
class ParticipantCreate(PersonBase):
    pass


# TODO Étape 2: définir les champs optionnels 'last_name' et 'first_name'
# (les champs sont optionnels afin de permettre des mises à jour partielles)
class ParticipantUpdate(BaseModel):
    # pensez à ajouter également : model_config = ConfigDict(extra="forbid")  # Empêche l'ajout de champs non définis
    last_name: Optional[str] = None
    first_name: Optional[str] = None
    model_config = ConfigDict(extra="forbid")

# TODO Étape 2: hériter de PersonBase, et ajouter 'id' (int)
class ParticipantRead(PersonBase):
    # pensez à ajouter également : model_config = ConfigDict(from_attributes=True)
    id: int
    model_config = ConfigDict(from_attributes=True)
