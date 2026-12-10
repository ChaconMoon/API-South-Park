"""
Define the KennyDeath data model used to represent Kenny's deaths in API responses.

Each KennyDeath instance contains the death identifier, episode reference,
description, image URL, and killer reference.
"""

from typing import Any

from pydantic import BaseModel, PrivateAttr

from src.model.ApiObject import ApiObject


class KennyDeath(BaseModel, ApiObject):
    """
    Represent a Kenny death entry in the South Park API.

    Inherits from:
        BaseModel: Pydantic model for data validation.
        ApiObject: Base interface for API response objects.

    Attributes:
        id (int): Unique identifier for the death entry.
        episode (dict[str, str]): Name and API URL of the episode.
        description (str): Description of how Kenny died.
        image (str): Full URL to the death image.
        killer (dict[str, str] | None): Name and API URL of the killer character.

    """

    id: int
    episode: dict[str, str]
    description: str
    image: str
    killer: dict[str, str] | None = None
    _base_url_prefix: str = PrivateAttr(default="")

    def __init__(self, db_object: Any, base_url: str = "") -> None:
        """
        Initialize a KennyDeath instance from a database-like object.

        Args:
            db_object (Any): Database or namespace object containing death fields.
            base_url (str): Base URL for constructing resource and image links.

        """
        prefix = f"{base_url.rstrip('/')}/" if base_url else ""
        killer_ref = getattr(db_object, "killer_ref", None)
        killer = (
            {
                "name": killer_ref.name,
                "url": f"{prefix}api/characters/{db_object.killer}",
            }
            if db_object.killer is not None and killer_ref is not None
            else None
        )
        data = {
            "id": db_object.id,
            "episode": {
                "name": db_object.episode_ref.name,
                "url": f"{prefix}api/episodes/{db_object.episode}",
            },
            "description": db_object.description,
            "image": f"{prefix}api/kenny_deaths/{db_object.id}/image",
            "killer": killer,
        }
        super().__init__(**data)
        self._base_url_prefix = prefix

    def toJSON(
        self,
        metadata: bool = False,
        total_results: int = 0,
        compact: bool = False,
    ) -> dict[str, Any]:
        """
        Convert the KennyDeath object to a JSON-compatible dictionary.

        Args:
            metadata (bool): Whether to include metadata in the response.
            total_results (int): Total number of records in the database.
            compact (bool): Whether to return a compact representation.

        Returns:
            dict[str, Any]: JSON-compatible dictionary representation.

        """
        if compact:
            return {
                "description": self.description,
                "url": f"{self._base_url_prefix}api/kenny_deaths/{self.id}",
            }
        if not metadata:
            return self.model_dump()
        return {
            "kenny_death": self.model_dump(),
            "metadata": {
                "total_kenny_deaths_in_database": total_results,
            },
        }
