from .hub import Hub
from .connection import Connection


class Drone:
    next_id: int = 1

    def __init__(self, start_hub: Hub) -> None:
        self.id: int = Drone.next_id
        Drone.next_id += 1

        self.current_hub: Hub = start_hub
        self.path: list[str] = []
        self.path_index: int = 0
        self.current_connection: Connection | None = None

    def set_path(self, path: list[str]) -> None:
        self.path = path

    def next_hub_name(self) -> str | None:
        if self.path_index + 1 >= len(self.path):
            return None

        return self.path[self.path_index + 1]
