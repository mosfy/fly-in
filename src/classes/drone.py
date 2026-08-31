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
        self.transit_target: Hub | None = None
        self.transit_remaining: int = 0
        self.waiting_after_restricted: bool = False

    def set_path(self, path: list[str]) -> None:
        """Set the path the drone must follow."""
        self.path = path

    def next_hub_name(self) -> str | None:
        """Return the next hub in the path, if present."""
        if self.path_index + 1 >= len(self.path):
            return None

        return self.path[self.path_index + 1]

    def is_in_transit(self) -> bool:
        """Return whether the drone is currently in transit."""
        return self.transit_remaining > 0 or self.transit_target is not None

    def schedule_restricted_move(self, target_hub: Hub) -> None:
        """Schedule arrival to a restricted destination for the next turn."""
        self.transit_target = target_hub
        self.transit_remaining = 1

    def complete_transit(self) -> Hub | None:
        """Finalize a delayed move once the transit time is complete."""
        if self.transit_target is None:
            return None

        target_hub = self.transit_target
        self.current_hub = target_hub
        self.transit_target = None
        self.transit_remaining = 0
        self.path_index += 1
        self.waiting_after_restricted = True
        return target_hub
