from .color_enum import Color
from .connection import Connection


class Hub():
    def __init__(self) -> None:
        self.name: str = ""
        self.cord: tuple[int, int] = 0, 0
        self.color: str = ""
        self.zone: str = "normal"
        self.max_drone: int = 1
        self.connection: list[Connection] = []

    def generate_hub(self, value: str) -> None:
        value = value.replace("[", "").replace("]", "")
        parts = value.split()

        self.name = parts[0]
        self.cord = (int(parts[1]), int(parts[2]))
        for part in parts[3:]:
            if part.startswith("zone="):
                _, zone = part.split("=", 1)
                self.zone = zone
            elif part.startswith("color="):
                _, color = part.split("=", 1)
                self.color = Color(color.lower())
            elif part.startswith("max_drones="):
                _, max_drone = part.split("=", 1)
                self.max_drone = int(max_drone)
            else:
                raise Exception(
                    f"invalid hub configuration: {part}, just read "
                    "the subject for more details about the configuration "
                    "of the hub..."
                )

    def conexion_hub(self, hub: "Hub", max_link_capacity: int = 1) -> None:
        connection = Connection(self, hub, max_link_capacity)
        self.connection.append(connection)
        hub.connection.append(connection)
