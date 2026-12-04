"""
Module defining the association table between characters and groups.

Avoids import-time database reflection so ORM models can be imported
and tested without a live PostgreSQL connection.
"""

from sqlalchemy import Column, ForeignKey, Integer, Table

from src.controller.database_base import Base

characters_group_table = Table(
    "characters_group",
    Base.metadata,
    Column("id_character", Integer, ForeignKey("characters.id"), primary_key=True),
    Column("id_group", Integer, ForeignKey("groups.id"), primary_key=True),
    extend_existing=True,
)
