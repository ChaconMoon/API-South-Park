"""FastAPI endpoints for South Park Kenny deaths resources."""

from typing import Annotated

from fastapi import APIRouter, Query, Request, Response
from fastapi.responses import StreamingResponse

from src.controller.others.kenny_deaths_controller import (
    get_kenny_death_by_id,
    get_kenny_death_image_by_id,
    get_kenny_deaths_list,
    get_random_kenny_death,
)

router = APIRouter(tags=["Others"])


def _apply_status_code(result: dict, response: Response) -> dict:
    """
    Set the HTTP status code on the FastAPI response from controller status.

    Args:
        result (dict): Dictionary returned by the Kenny deaths controller.
        response (Response): FastAPI response object whose status code is updated.

    Returns:
        dict: The original controller result dictionary.

    """
    status = result.get("status")
    if status == "Not Found":
        response.status_code = 404
    elif status in ("Database Not Available", "failed"):
        response.status_code = 500
    return result


@router.get("/api/kenny_deaths/random")
def show_random_kenny_death(
    request: Request, response: Response, metadata: bool = False
) -> dict:
    """
    Retrieve a random Kenny death entry.

    Args:
        request (Request): FastAPI request object containing the base URL.
        response (Response): FastAPI response object for HTTP status codes.
        metadata (bool): Whether to include metadata in the response.

    Returns:
        dict: Random Kenny death payload or standardized error dict.

    """
    result = get_random_kenny_death(base_url=str(request.base_url), metadata=metadata)
    return _apply_status_code(result, response)


@router.get("/api/kenny_deaths/{death_id}/image")
def show_kenny_death_image(
    death_id: int,
    size: Annotated[str, Query(pattern="^(original|small|medium|large)$")] = "original",
) -> StreamingResponse:
    """
    Stream a Kenny death image in WEBP format at the requested size.

    Args:
        death_id (int): Unique identifier of the Kenny death record.
        size (str): Target image size ("original", "small", "medium", or "large").

    Returns:
        StreamingResponse: WEBP image stream or 404/500 error response.

    """
    return get_kenny_death_image_by_id(death_id=death_id, size=size)


@router.get("/api/kenny_deaths/{death_id}")
def show_kenny_death_by_id(
    request: Request, response: Response, death_id: int, metadata: bool = False
) -> dict:
    """
    Retrieve a specific Kenny death entry by ID.

    Args:
        request (Request): FastAPI request object containing the base URL.
        response (Response): FastAPI response object for HTTP status codes.
        death_id (int): Unique identifier of the Kenny death record.
        metadata (bool): Whether to include metadata in the response.

    Returns:
        dict: Serialized Kenny death payload or standardized error dict.

    """
    result = get_kenny_death_by_id(
        id=death_id, base_url=str(request.base_url), metadata=metadata
    )
    return _apply_status_code(result, response)


@router.get("/api/kenny_deaths")
def show_kenny_deaths_list(
    request: Request,
    response: Response,
    limit: int = 0,
    compact: bool = False,
    episode_id: int | None = None,
    killer_id: int | None = None,
    search: str | None = None,
) -> dict:
    """
    Retrieve a filtered list of Kenny death entries ordered by ID.

    Args:
        request (Request): FastAPI request object containing the base URL.
        response (Response): FastAPI response object for HTTP status codes.
        limit (int): Maximum number of entries to return (0 for unlimited).
        compact (bool): Whether to return compact serialized entries.
        episode_id (int | None): Optional filter by episode ID.
        killer_id (int | None): Optional filter by killer character ID.
        search (str | None): Optional case-insensitive text search in description.

    Returns:
        dict: Indexed Kenny deaths dictionary or standardized error dict.

    """
    result = get_kenny_deaths_list(
        base_url=str(request.base_url),
        limit=limit,
        compact=compact,
        episode_id=episode_id,
        killer_id=killer_id,
        search=search,
    )
    return _apply_status_code(result, response)
