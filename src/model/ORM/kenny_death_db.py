"""
Define the KennyDeathDB table model and relationships.

Maps the ``kenny_deaths`` PostgreSQL table to SQLAlchemy ORM.
"""

from typing import TYPE_CHECKING

from sqlalchemy import Column, ForeignKey, Integer, Text
from sqlalchemy.orm import relationship

from src.controller.database_base import Base

if TYPE_CHECKING:
    from src.model.ORM.characters_db import CharacterDB  # noqa: F401
    from src.model.ORM.episode_db import EpisodeDB  # noqa: F401


class KennyDeathDB(Base):
    """
    Represent a row in the ``kenny_deaths`` PostgreSQL table.

    Attributes:
        id (int): Primary key of the Kenny death entry.
        episode (int): Foreign key referencing ``episodes.id``.
        image (str): Relative path to the death image asset.
        killer (int | None): Optional foreign key referencing ``characters.id``.
        description (str | None): Optional description of Kenny's death.

    """

    __tablename__ = "kenny_deaths"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True)
    episode = Column(Integer, ForeignKey("episodes.id"), nullable=False)
    image = Column(Text, nullable=False)
    killer = Column(Integer, ForeignKey("characters.id"), nullable=True)
    description = Column(Text, nullable=True)

    episode_ref = relationship("EpisodeDB", back_populates="kenny_deaths")
    killer_ref = relationship("CharacterDB", back_populates="kenny_deaths")
