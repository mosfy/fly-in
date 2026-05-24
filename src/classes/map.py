from .hub import Hub
import sys


class Map:
    """Immutable representation of a Fly-in map configuration.

    The class parses input lines from a configuration file and preserves
    the created hubs, start/end points, connections and drone count.
    """

    def __init__(self) -> None:
        self.nb_drone: int = 0
        self.start: Hub | None = None
        self.end: Hub | None = None
        self.hubs: dict[str, Hub] = {}

    def parse_nb_drones(self, value: str) -> None:
        """Parse the number of drones from a configuration line."""
        try:
            self.nb_drone = int(value)
        except ValueError as e:
            print(e)

    def parse_start_hub(self, value: str) -> None:
        """Parse and store the starting hub of the map."""
        if not self.nb_drone:
            raise Exception(
                "before put your start_hub you MUST have "
                "the number of drone..."
            )
        try:
            hub = Hub()
            name = value.split()[0]
            hub.generate_hub(value)
            self.start = hub
            self.hubs[name] = hub
        except Exception as e:
            print(e)

    def parse_end_hub(self, value: str) -> None:
        """Parse and store the destination hub of the map."""
        if not self.nb_drone:
            raise Exception(
                "before put your end_hub you MUST have "
                "the number of drone..."
            )
        if not self.start:
            raise Exception(
                "before put your end_hub you MUST have "
                "an start_hub..."
            )
        try:
            hub = Hub()
            name = value.split()[0]
            hub.generate_hub(value)
            self.end = hub
            self.hubs[name] = self.end
        except Exception as e:
            print(e)

    def parse_hub(self, value: str) -> None:
        """Parse a regular hub definition and add it to the map."""
        if not self.start:
            raise Exception(
                "before put your hub you MUST have an start_hub..."
            )
        if not self.nb_drone:
            raise Exception(
                "before put your hub you MUST have "
                "the number of drone..."
            )
        name = value.split()[0]
        if name in self.hubs:
            raise Exception(f"hub {name} already exist...")
        hub = Hub()
        hub.generate_hub(value)
        self.hubs[name] = hub

    def parse_connection(self, value: str) -> None:
        """Parse a connection line and connect two existing hubs."""
        if not self.start:
            raise Exception(
                "before put your connection you MUST have "
                "an start_hub..."
            )
        if not self.end:
            raise Exception(
                "before put your connection you MUST have "
                "an end_hub..."
            )
        if not self.nb_drone:
            raise Exception(
                "before put your connection you MUST have "
                "the number of drone..."
            )
        part = value.split()
        hub1, hub2 = part[0].split("-", 1)
        if hub1 not in self.hubs:
            raise ValueError(
                f"hub {hub1} doesn't exist you can't connect it... "
                "think man think"
            )
        if hub2 not in self.hubs:
            raise ValueError(
                f"hub {hub2} doesn't exist you can't connect it... "
                "think man think"
            )
        if len(part) == 2:
            _, max_link_capacity = part[1].split("=", 1)
            self.hubs[hub1].conexion_hub(
                self.hubs[hub2], int(max_link_capacity)
            )
        else:
            self.hubs[hub1].conexion_hub(self.hubs[hub2])

    def load_config(self) -> None:
        """Load the map configuration from the first command line argument."""
        with open(sys.argv[1], "r") as f:
            contenu = f.read()
            for line in contenu.splitlines():
                line = line.strip()
                if not line:
                    continue
                if line.startswith("#"):
                    continue
                key, value = line.split(":")
                if key == "nb_drones":
                    self.parse_nb_drones(value)
                if key == "start_hub":
                    self.parse_start_hub(value)
                if key == "hub":
                    self.parse_hub(value)
                if key == "end_hub":
                    self.parse_end_hub(value)
                if key == "connection":
                    self.parse_connection(value)

    def print_map(self) -> None:
        """Print a summary of the loaded map and its connections."""
        print("===== MAP =====")

        print(f"Number of drones: {self.nb_drone}")

        if self.start:
            print(f"Start: {self.start.name}")

        if self.end:
            print(f"End: {self.end.name}")

        print("\nHubs:")

        for name, hub in self.hubs.items():
            print(f"\n{name}")
            print(f"  Coord: {hub.cord}")
            print(f"  Zone: {hub.zone}")
            print(f"  Color: {hub.color}")
            print(f"  Max drones: {hub.max_drone}")

            print("  Connections:", end=" ")

            if not hub.connection:
                print("None")
            else:
                names = []

                for conn in hub.connection:
                    if conn.hub1 == hub:
                        names.append((conn.hub2.name, conn.max_link_capacity))
                    else:
                        names.append((conn.hub1.name, conn.max_link_capacity))

                print(names, end="")
            print()
