from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .hub import Hub


class Connection:
    """Represents a link between two hubs with a maximum capacity."""

    def __init__(
        self,
        hub1: "Hub",
        hub2: "Hub",
        max_link_capacity: int,
    ) -> None:
        """Initialize the connection between two hubs."""
        self.hub1: "Hub" = hub1
        self.hub2: "Hub" = hub2
        self.max_link_capacity: int = max_link_capacity
