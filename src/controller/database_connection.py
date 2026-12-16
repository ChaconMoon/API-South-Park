"""
Module written by Carlos Chacón.

This module handles database connectivity for the South Park API. It manages
database connections, sessions, and query execution using SQLAlchemy. The module
implements connection pooling and retry logic for improved reliability.
"""

import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.model.ORM.characters_group_table import characters_group_table

# Global connection variables
_connection = None
_localSesion = None


def get_database_connection():
    """
    Initialize and return a database connection with pooling configuration.

    Creates a new connection if none exists, using environment variables for
    connection parameters. Uses smaller, short-lived pooling on Vercel serverless.

    Returns:
        SQLAlchemy Engine: Configured database connection engine

    Connection Parameters:
        pool_size: Maximum number of permanent connections
        max_overflow: Maximum number of additional temporary connections
        pool_recycle: Time (seconds) before connections are recycled
        pool_pre_ping: Whether to verify connection before use
        pool_timeout: Maximum time to wait for connection

    """
    global _connection, _localSesion
    load_dotenv()

    if _connection:
        return _connection

    database_url = (
        os.getenv("SOUTHPARK_DATABASE_URL")
        or os.getenv("DATABASE_URL")
        or os.getenv("POSTGRES_URL")
    )
    is_serverless = bool(os.getenv("VERCEL"))

    _connection = create_engine(
        database_url,
        pool_size=2 if is_serverless else 5,
        max_overflow=3 if is_serverless else 10,
        pool_recycle=300 if is_serverless else 3600,
        pool_pre_ping=True,
        pool_timeout=30,
    )
    _localSesion = sessionmaker(autocommit=False, autoflush=False, bind=_connection)
    return _connection


def get_character_group_table():
    """
    Return the SQLAlchemy Table object for 'characters_group'.

    Returns:
        SQLAlchemy Table: Table object representing 'characters_group'.

    """
    return characters_group_table


def get_database_session():
    """
    Get or create a database session.

    Returns an existing session if available, otherwise creates a new one.

    Returns:
        SQLAlchemy Session: Database session object for executing queries

    """
    global _localSesion
    if _localSesion is None:
        get_database_connection()
    return _localSesion()
