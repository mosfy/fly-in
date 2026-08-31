from .hub import Hub
from .connection import Connection


class Drone:
    """Represents a drone that follows a path between hubs."""

    next_id: int = 1

    def __init__(self, start_hub: Hub) -> None:
        """Create a drone from the starting hub."""
        self.id: int = Drone.next_id
        Drone.next_id += 1

        self.current_hub: Hub = start_hub
        self.path: list[str] = []
        self.path_index: int = 0
        self.current_connection: Connection | None = None

    def set_path(self, path: list[str]) -> None:
        """Set the path the drone must follow."""
        self.path = path

    def next_hub_name(self) -> str | None:
        """Return the next hub in the path, if present."""
        if self.path_index + 1 >= len(self.path):
            return None

        return self.path[self.path_index + 1]
