from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.member import Member
from sqlalchemy.exc import SQLAlchemyError
from app.core.exceptions import DALException

async def get_member(db: AsyncSession, member_id: int):
    """Récupère un membre par son ID."""
    try:
        result = await db.execute(select(Member).where(Member.id == member_id))
        return result.scalar_one_or_none()
    except SQLAlchemyError as e:
        raise DALException(f"Erreur lors de la récupération du membre {member_id}", original_exception=e)

async def get_members(db: AsyncSession, skip: int = 0, limit: int = 100):
    """Récupère une liste de membres avec pagination."""
    try:
        result = await db.execute(select(Member).offset(skip).limit(limit))
        return result.scalars().all()
    except SQLAlchemyError as e:
        raise DALException("Erreur lors de la récupération des membres", original_exception=e)

async def create_member(db: AsyncSession, member: Member):
    """Crée un nouveau membre."""
    try:
        db.add(member)
        await db.commit()
        await db.refresh(member)
        return member
    except SQLAlchemyError as e:
        await db.rollback()
        raise DALException("Erreur lors de la création du membre", original_exception=e)
