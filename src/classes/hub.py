from .color_enum import Color
from .connection import Connection


class Hub():
    """Represents a hub in the network with its coordinates and connections."""

    def __init__(self) -> None:
        """Initialize an empty hub with default values."""
        self.name: str = ""
        self.cord: tuple[int, int] = (0, 0)
        self.color: Color | None = None
        self.zone: str = "normal"
        self.max_drone: int = 1
        self.connection: list[Connection] = []

    def generate_hub(self, value: str) -> None:
        """Parse a hub description and populate its attributes."""
        value = value.replace("[", "").replace("]", "")
        parts = value.split()

        self.name = parts[0]
        if '-' in self.name or ' ' in self.name:
            raise ValueError(
                f"hub name '{self.name}' contains invalid "
                f"character '-' or space"
            )
        if len(parts) < 3:
            raise ValueError(f"hub '{self.name}' missing coordinates")
        try:
            x = int(parts[1])
            y = int(parts[2])
        except ValueError:
            raise ValueError(
                f"hub '{self.name}' has non-integer coordinates: "
                f"'{parts[1]}' '{parts[2]}'"
            )

        self.cord = (x, y)
        metadata_seen = set()

        for part in parts[3:]:
            key = part.split("=", 1)[0]

            if key in metadata_seen:
                raise ValueError(
                    f"Metadata '{key}' is defined more than once for "
                    f"hub '{self.name}'"
                )

            metadata_seen.add(key)

            if part.startswith("zone="):
                _, zone = part.split("=", 1)
                valid_zones = {"normal", "blocked", "restricted", "priority"}
                normalized_zone = zone.lower()
                if normalized_zone not in valid_zones:
                    raise ValueError(
                        f"Invalid zone type '{zone}' for hub '{self.name}'"
                    )
                self.zone = normalized_zone

            elif part.startswith("color="):
                _, color = part.split("=", 1)
                normalized = color.lower()
                try:
                    self.color = Color[normalized]
                except KeyError as exc:
                    raise ValueError(
                        f"Unknown color '{color}' for hub '{self.name}'"
                    ) from exc

            elif part.startswith("max_drones="):
                try:
                    _, max_drone = part.split("=", 1)
                    self.max_drone = int(max_drone)
                    if self.max_drone <= 0:
                        raise ValueError(
                            f"max_drones for hub '{self.name}' "
                            f"must be greater than 0"
                        )
                except ValueError:
                    raise ValueError(
                        f"Invalid max_drones value for hub '{self.name}'"
                    )

            else:
                raise ValueError(
                    f"Unknown metadata '{part}' for hub '{self.name}'"
                )

    def conexion_hub(self, hub: "Hub", max_link_capacity: int = 1) -> None:
        """Create a connection between this hub and another hub."""
        for connection in self.connection:
            if (
                connection.hub1 == hub
                or connection.hub2 == hub
            ):
                raise Exception(
                    f"Connection between '{self.name}' and "
                    f"'{hub.name}' already exists"
                )
        connection = Connection(self, hub, max_link_capacity)
        self.connection.append(connection)
        hub.connection.append(connection)
