"""Controller logic for retrieving Kenny death records from the database."""

import io

from fastapi import Response
from fastapi.responses import StreamingResponse
from PIL import Image
from sqlalchemy import func
from sqlalchemy.exc import OperationalError

from src.controller import database_connection
from src.model.kenny_death import KennyDeath
from src.model.ORM.kenny_death_db import KennyDeathDB


def get_kenny_death_by_id(id: int, base_url: str = "", metadata: bool = False) -> dict:
    """
    Retrieve a Kenny death entry by its unique ID.

    Args:
        id (int): Unique identifier of the Kenny death record.
        base_url (str): Base URL for generating API and asset URLs.
        metadata (bool): Whether to include metadata in the response.

    Returns:
        dict: Serialized Kenny death payload or standardized error dict.

    """
    session = None
    try:
        session = database_connection.get_database_session()
        kenny_death_db = session.query(KennyDeathDB).filter(KennyDeathDB.id == id).first()
        if kenny_death_db is None:
            raise AttributeError("Kenny Death Not Found")
        kenny_death = KennyDeath(kenny_death_db, base_url)
        if metadata:
            death_count = session.query(KennyDeathDB).count()
            return kenny_death.toJSON(metadata=metadata, total_results=death_count)
        return kenny_death.toJSON()
    except AttributeError as e:
        return {"error": str(e), "status": "Not Found"}
    except OperationalError as e:
        return {"error": str(e), "status": "Database Not Available"}
    except Exception as e:
        return {"error": str(e), "status": "failed"}
    finally:
        if session is not None:
            session.close()


def get_random_kenny_death(base_url: str = "", metadata: bool = False) -> dict:
    """
    Retrieve a random Kenny death entry from the database.

    Args:
        base_url (str): Base URL for generating API and asset URLs.
        metadata (bool): Whether to include metadata in the response.

    Returns:
        dict: Serialized random Kenny death payload or standardized error dict.

    """
    session = None
    try:
        session = database_connection.get_database_session()
        kenny_death_db = session.query(KennyDeathDB).order_by(func.random()).first()
        if kenny_death_db is None:
            raise AttributeError("Kenny Death Not Found")
        kenny_death = KennyDeath(kenny_death_db, base_url)
        if metadata:
            death_count = session.query(KennyDeathDB).count()
            return kenny_death.toJSON(metadata=metadata, total_results=death_count)
        return kenny_death.toJSON()
    except AttributeError as e:
        return {"error": str(e), "status": "Not Found"}
    except OperationalError as e:
        return {"error": str(e), "status": "Database Not Available"}
    except Exception as e:
        return {"error": str(e), "status": "failed"}
    finally:
        if session is not None:
            session.close()


KENNY_DEATH_FILTERS = [
    (
        "episode_id",
        lambda query, value: query.filter(KennyDeathDB.episode == value),
    ),
    (
        "killer_id",
        lambda query, value: query.filter(KennyDeathDB.killer == value),
    ),
    (
        "search",
        lambda query, value: query.filter(KennyDeathDB.description.ilike(f"%{value}%")),
    ),
]


def apply_kenny_death_filters(query, filters: dict):
    """
    Apply optional filters and ID ordering to a KennyDeathDB query.

    Args:
        query: Initial SQLAlchemy query object for KennyDeathDB.
        filters (dict): Filter mapping for episode_id, killer_id, and search.

    Returns:
        The filtered and ID-ordered SQLAlchemy query object.

    """
    for key, apply_fn in KENNY_DEATH_FILTERS:
        value = filters.get(key)
        if value is not None and value != "":
            query = apply_fn(query, value)
    return query.order_by(KennyDeathDB.id.asc())


def get_kenny_deaths_list(
    base_url: str = "",
    limit: int = 0,
    compact: bool = False,
    episode_id: int | None = None,
    killer_id: int | None = None,
    search: str | None = None,
) -> dict:
    """
    Retrieve a list of Kenny death entries ordered by ID with optional filters.

    Args:
        base_url (str): Base URL for generating API and asset URLs.
        limit (int): Maximum number of results to return. 0 means no limit.
        compact (bool): Whether to serialize each entry in compact format.
        episode_id (int | None): Optional episode ID filter.
        killer_id (int | None): Optional killer character ID filter.
        search (str | None): Optional case-insensitive text search on description.

    Returns:
        dict: Dictionary containing indexed Kenny deaths or standardized error dict.

    """
    session = None
    try:
        session = database_connection.get_database_session()
        query = apply_kenny_death_filters(
            session.query(KennyDeathDB),
            {
                "episode_id": episode_id,
                "killer_id": killer_id,
                "search": search,
            },
        )
        if limit > 0:
            query = query.limit(limit)
        kenny_deaths_list = query.all()
        if not kenny_deaths_list:
            return {
                "error": "No Kenny deaths found matching the criteria.",
                "status": "Not Found",
            }
        return {
            "kenny_deaths": {
                index: KennyDeath(death_db, base_url).toJSON(compact=compact)
                for index, death_db in enumerate(kenny_deaths_list)
            }
        }
    except OperationalError as e:
        return {"error": str(e), "status": "Database Not Available"}
    except Exception as e:
        return {"error": str(e), "status": "failed"}
    finally:
        if session is not None:
            session.close()


def get_kenny_death_image_by_id(
    death_id: int, size: str = "original"
) -> StreamingResponse:
    """
    Retrieve and optionally resize a Kenny death image in WEBP format.

    Args:
        death_id (int): Unique identifier of the Kenny death record.
        size (str): Target size ("original", "large", "medium", or "small").

    Returns:
        StreamingResponse: WEBP image stream or plain-text error response.

    """
    sizes = {"large": (1280, 720), "medium": (960, 540), "small": (640, 480)}
    session = None
    try:
        session = database_connection.get_database_session()

        kenny_death_db = (
            session.query(KennyDeathDB).filter(KennyDeathDB.id == death_id).first()
        )
        if kenny_death_db is None:
            return Response(status_code=404)
        try:
            image = Image.open("./" + kenny_death_db.image.lstrip("/"))
        except FileNotFoundError:
            return Response(status_code=404)
        if size != "original":
            image.thumbnail(sizes[size])
        buffer = io.BytesIO()
        image.save(buffer, format="WEBP")
        buffer.seek(0)
        return StreamingResponse(buffer, media_type="image/webp", status_code=200)
    except OperationalError:
        return Response(status_code=500)
    finally:
        if session is not None:
            session.close()
