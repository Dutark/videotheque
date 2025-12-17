from typing import List

from app.models.genre import Genre
from app.repositories._base_client import api_client


class GenreRepository:
    async def list(self) -> List[Genre]:
        # TODO : (Étape 2) Remplacer la ligne suivante par un appel à
        response = await api_client._request("GET", "/genres/")
        # La ligne ci-dessous doit être décommentée une fois le TODO complété
        return [Genre.model_validate(g) for g in response.json()]


genre_repository = GenreRepository()