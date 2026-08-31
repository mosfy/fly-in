import heapq
import sys

from .hub import Hub


class Map:
    """Represents the network map, its hubs, and their connections."""

    def __init__(self) -> None:
        """Initialize an empty map before loading configuration."""
        self.nb_drone: int = 0
        self.start: Hub | None = None
        self.end: Hub | None = None
        self.hubs: dict[str, Hub] = {}

    def parse_nb_drones(self, value: str | int) -> None:
        """Convert and validate the requested number of drones."""
        self.nb_drone = int(value)
        if self.nb_drone <= 0:
            raise ValueError("you need at least one drone...")

    def parse_start_hub(self, value: str) -> None:
        """Add the starting hub to the map."""
        if self.start:
            raise Exception("you need just one start")
        if not self.nb_drone:
            raise Exception("before put your start_hub you MUST"
                            "have the number of drone...")
        hub = Hub()
        name = value.split()[0]
        hub.generate_hub(value)
        self.start = hub
        self.hubs[name] = hub

    def parse_end_hub(self, value: str) -> None:
        """Add the destination hub to the map."""
        if not self.nb_drone:
            raise Exception("before put your end_hub you MUST have the"
                            "number of drone...")
        if not self.start:
            raise Exception("before put your end_hub you MUST have an"
                            "start_hub...")

        if self.end:
            raise Exception("only ONE end_hub !")
        hub = Hub()
        name = value.split()[0]
        hub.generate_hub(value)
        self.end = hub
        self.hubs[name] = self.end

    def parse_hub(self, value: str) -> None:
        """Add an intermediate hub to the map."""
        if not self.start:
            raise Exception("A start hub must be defined before adding"
                            "other hubs")
        if not self.nb_drone:
            raise Exception("before put your hub you MUST have"
                            "the number of drone...")
        name = value.split()[0]
        hub = Hub()
        hub.generate_hub(value)
        for hub_name in self.hubs.keys():
            if name == hub_name:
                raise Exception("one name for one hub")
        self.hubs[name] = hub

    def parse_connection(self, value: str) -> None:
        """Add a connection between two existing hubs."""
        value = value.replace("[", "").replace("]", "")
        parts = value.split()
        hub1, hub2 = parts[0].split("-", 1)
        if hub1 not in self.hubs:
            raise Exception(f"connection references unknown hub '{hub1}'")
        if hub2 not in self.hubs:
            raise Exception(f"connection references unknown hub '{hub2}'")

        if len(parts) == 2:
            _, max_link_capacity = parts[1].split("=", 1)
            try:
                max_cap = int(max_link_capacity)
            except ValueError:
                raise ValueError(
                    f"Invalid max_link_capacity value for "
                    f"connection '{hub1}-{hub2}'"
                )
            if max_cap <= 0:
                raise ValueError(
                    f"max_link_capacity for connection "
                    f"'{hub1}-{hub2}' must be greater than 0"
                )
            self.hubs[hub1].conexion_hub(self.hubs[hub2], max_cap)
        else:
            self.hubs[hub1].conexion_hub(self.hubs[hub2])

    def load_config(self) -> None:
        """Load the network configuration from the file passed in argv."""
        nb_line = 0
        try:
            with open(sys.argv[1], "r") as f:
                contenu = f.read()
                for line in contenu.splitlines():
                    nb_line += 1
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
        except Exception as e:
            raise Exception(f"Error on line {nb_line - 1}: {e}")

    def print_map(self) -> None:
        """Display the map and information for each hub."""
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
                        names.append(conn.hub2.name)
                    else:
                        names.append(conn.hub1.name)

                print(names, end="")
            print()

    def dijkstra(self) -> tuple[dict[str, float], dict[str, str | None]]:
        """Compute the shortest distances from the starting hub."""
        if self.start is None:
            raise ValueError("No start hub set for Dijkstra")

        start_name = self.start.name

        if start_name not in self.hubs:
            raise KeyError(f"Start hub '{start_name}' not found in map")

        distances = {name: float('inf') for name in self.hubs}
        previous: dict[str, str | None] = {name: None for name in self.hubs}
        priority_count = {name: -1 for name in self.hubs}
        distances[start_name] = 0
        priority_count[start_name] = 0
        queue: list[tuple[float, int, str]] = [(0, 0, start_name)]
        visited: set[str] = set()

        while queue:
            current_distance, negative_priority, current_name = (
                heapq.heappop(queue)
            )
            if current_name in visited:
                continue

            visited.add(current_name)
            current_priority_count = -negative_priority
            if self.end and current_name == self.end.name:
                break
            current_hub = self.hubs[current_name]

            for connection in current_hub.connection:
                if connection.hub1 == current_hub:
                    neighbor = connection.hub2
                else:
                    neighbor = connection.hub1
                neighbor_name = neighbor.name
                if neighbor.zone == "blocked":
                    continue
                weight = 1
                if neighbor.zone == "restricted":
                    weight = 2
                new_distance = current_distance + weight
                new_priority_count = current_priority_count

                if neighbor.zone == "priority":
                    new_priority_count += 1

                if new_distance < distances[neighbor_name]:
                    distances[neighbor_name] = new_distance
                    priority_count[neighbor_name] = new_priority_count
                    previous[neighbor_name] = current_name
                    heapq.heappush(
                        queue,
                        (
                            new_distance,
                            -new_priority_count,
                            neighbor_name
                        )
                    )
                elif (
                    new_distance == distances[neighbor_name]
                    and new_priority_count > priority_count[neighbor_name]
                ):
                    priority_count[neighbor_name] = new_priority_count
                    previous[neighbor_name] = current_name

                    heapq.heappush(
                        queue,
                        (
                            new_distance,
                            -new_priority_count,
                            neighbor_name
                        )
                    )

        return distances, previous

    def shortest_path(self, end_name: str | None = None) -> list[str]:
        """Return the shortest path to the final hub."""
        if end_name is None:
            if not self.end:
                raise Exception("No end hub set for shortest path")

            end_name = self.end.name

        distances, previous = self.dijkstra()

        if distances[end_name] == float('inf'):
            return []

        path: list[str] = []
        current: str | None = end_name

        while current is not None:
            path.append(current)
            previous_hub = previous[current]
            current = previous_hub

        path.reverse()

        return path
