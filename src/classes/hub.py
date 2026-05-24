"""Hub model for Fly-in maps, including parsing and bidirectional connections."""

from .connection import Connection


class Hub:
    """Represents a single hub in the Fly-in network.

    Attributes:
        name: Hub identifier.
        cord: Tuple containing the hub coordinates (x, y).
        color: Optional hub color label.
        zone: Operational zone name.
        max_drone: Maximum number of drones allowed at this hub.
        connection: List of connections attached to the hub.
    """

    def __init__(self) -> None:
        self.name: str = ""
        self.cord: tuple[int, int] = 0, 0
        self.color: str = ""
        self.zone: str = "normal"
        self.max_drone: int = 1
        self.connection: list[Connection] = []

    def generate_hub(self, value: str) -> None:
        """Parse a hub definition string and populate hub attributes.

        Args:
            value: Hub definition line, e.g. "A 1 2 zone=normal color=red max_drones=2".
        """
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
                self.color = color.lower()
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
        """Connect this hub to another hub with a capacity-limited edge.

        Args:
            hub: The other hub to connect.
            max_link_capacity: Maximum number of drones that can use the link.
        """
        connection = Connection(self, hub, max_link_capacity)
        self.connection.append(connection)
        hub.connection.append(connection)
