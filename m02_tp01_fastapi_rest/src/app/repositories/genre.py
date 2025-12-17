from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import app.models.genre as models
from sqlalchemy.exc import SQLAlchemyError
from app.core.exceptions import DALException

async def get_genres(db: AsyncSession):
    """Récupère tous les genres de la base de données."""
    try:
        stmt = select(models.Genre)
        result = await db.execute(stmt)
        return result.scalars().all()
    except SQLAlchemyError as e:
        raise DALException("Erreur lors de la récupération des genres", original_exception=e)

async def create_genre(db: AsyncSession, name: str):
    """Crée un nouveau genre dans la base de données."""
    try:
        new_genre = models.Genre(name=name)
        db.add(new_genre)
        await db.commit()
        await db.refresh(new_genre)
        return new_genre
    except SQLAlchemyError as e:
        await db.rollback()
        raise DALException("Erreur lors de la création du genre", original_exception=e)