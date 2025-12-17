from pydantic import BaseModel, ConfigDict

from app.schemas.member import MemberRead

# TODO Étape 2: définir les champs 'note' (int) et 'comment' (str)
class OpinionBase(BaseModel):
    note: int
    comment: str


# TODO Étape 2: ajouter champs 'member_id' (int)
class OpinionCreate(OpinionBase):
    member_id: int


# TODO Étape 2: ajouter 'id' (int), 'movie_id' (int), 'member' (MemberRead)
class OpinionRead(OpinionBase):
    # champs id
    id: int
    # champs movie_id
    movie_id: int
    # champs member
    member: MemberRead
    # ajouter également : model_config = ConfigDict(from_attributes=True)
    model_config = ConfigDict(from_attributes=True)
