import heapq
import sys

from .hub import Hub


class Map:
    def __init__(self) -> None:
        self.nb_drone: int = 0
        self.start: Hub | None = None
        self.end: Hub | None = None
        self.hubs: dict[str, Hub] = {}

    def parse_nb_drones(self, value: int) -> None:
        try:
            self.nb_drone = int(value)
        except ValueError as e:
            print(e)

    def parse_start_hub(self, value: str) -> None:
        if not self.nb_drone:
            raise Exception("before put your start_hub you MUST"
                            "have the number of drone...")
        try:
            hub = Hub()
            name = value.split()[0]
            hub.generate_hub(value)
            self.start = hub
            self.hubs[name] = hub
        except Exception as e:
            print(e)

    def parse_end_hub(self, value: str) -> None:
        if not self.nb_drone:
            raise Exception("before put your end_hub you MUST have the"
                            "number of drone...")
        if not self.start:
            raise Exception("before put your end_hub you MUST have an"
                            "start_hub...")
        try:
            hub = Hub()
            name = value.split()[0]
            hub.generate_hub(value)
            self.end = hub
            self.hubs[name] = self.end
        except Exception as e:
            print(e)

    def parse_hub(self, value: str) -> None:
        if not self.start:
            raise Exception("before put your hub you MUST have"
                            "an start_hub...")
        if not self.nb_drone: 
            raise Exception("before put your hub you MUST have"
                            "the number of drone...")
        try:
            name = value.split()[0]
            hub = Hub()
            hub.generate_hub(value)
            self.hubs[name] = hub
        except Exception as e:
            print(e)

    def parse_connection(self, value: str) -> None:
        value = value.replace("[", "").replace("]", "")
        parts = value.split()
        hub1, hub2 = parts[0].split("-", 1)
        if len(parts) == 2:
            _, max_link_capacity = parts[1].split("=", 1)
            self.hubs[hub1].conexion_hub(self.hubs[hub2], int(max_link_capacity))
        else:
            self.hubs[hub1].conexion_hub(self.hubs[hub2])

    def load_config(self) -> None:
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
        start_name = self.start.name

        if start_name not in self.hubs:
            raise KeyError(f"Start hub '{start_name}' not found in map")

        distances = {name: float('inf') for name in self.hubs}
        previous = {name: None for name in self.hubs}
        distances[start_name] = 0

        queue: list[tuple[float, str]] = [(0, start_name)]
        visited: set[str] = set()

        while queue:
            current_distance, current_name = heapq.heappop(queue)
            if current_name in visited:
                continue
            visited.add(current_name)

            if self.end and current_name == self.end.name:
                break

            current_hub = self.hubs[current_name]
            for connection in current_hub.connection:
                neighbor = connection.hub2 if connection.hub1 == current_hub else connection.hub1
                neighbor_name = neighbor.name
                priority = 0:
                if neighbor.zone == "restricted":
                    weight = 2
                else if:
                    weight = 1
                new_distance = current_distance + weight

                if new_distance < distances[neighbor_name]:
                    distances[neighbor_name] = new_distance
                    previous[neighbor_name] = current_name
                    heapq.heappush(queue, (new_distance, neighbor_name))

        return distances, previous

    def shortest_path(self, end_name: str | None = None) -> list[str]:
        if end_name is None:
            if not self.end:
                raise Exception("No end hub set for shortest path")
            end_name = self.end.name

        distances, previous = self.dijkstra()
        if distances[end_name] == float('inf'):
            return []

        path: list[str] = []
        current = end_name
        while current is not None:
            path.append(current)
            current = previous[current]

        path.reverse()
        return path
