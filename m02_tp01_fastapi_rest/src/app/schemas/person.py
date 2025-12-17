from pydantic import BaseModel, ConfigDict
from typing import Optional

# TODO Étape 2: définir les champs 'last_name' et 'first_name'
# (attention ce second champs est optionnel, il faut alors utiliser "Optional" de typing)
class PersonBase(BaseModel):
    last_name: str
    first_name: Optional[str] = None


class PersonCreate(PersonBase):
    pass


# TODO Étape 2: ajouter le champ 'id'
class PersonRead(PersonBase):
    # créer le champs 'id' ici
    # ajouter également : model_config = ConfigDict(from_attributes=True)
    id: int
    model_config = ConfigDict(from_attributes=True)