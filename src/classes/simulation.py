from .map import Map
from .hub import Hub
from .connection import Connection
from .drone import Drone
from .color_enum import Color


class Simulation:
    def __init__(self, map: Map) -> None:
        self.map: Map = map
        self.drones: list[Drone] = []
        self.turn: int = 0

    def create_drones(self) -> None:
        path: list[str] = self.map.shortest_path()

        if not path:
            raise ValueError("No valid path from start hub to end hub")

        for _ in range(self.map.nb_drone):
            drone: Drone = Drone(self.map.start)
            drone.set_path(path)
            self.drones.append(drone)

    def all_drones_finished(self) -> bool:
        for drone in self.drones:
            if drone.current_hub != self.map.end:
                return False

        return True

    def count_drones_on_hub(self, hub: Hub) -> int:
        count: int = 0

        for drone in self.drones:
            if drone.current_hub == hub:
                count += 1

        return count

    def get_color(self, color: str) -> str:
        color_name = str(color).strip().lower()
        try:
            return getattr(Color, color_name)
        except Exception:
            return Color.reset

    def get_connection(
        self,
        hub1: Hub,
        hub2: Hub
    ) -> Connection | None:
        for connection in hub1.connection:
            if (
                connection.hub1 == hub1
                and connection.hub2 == hub2
            ) or (
                connection.hub1 == hub2
                and connection.hub2 == hub1
            ):
                return connection

        return None

    def play_turn(self) -> None:
        planned_moves: list[
            tuple[Drone, Hub, Connection]
        ] = []

        hub_incoming: dict[str, int] = {}
        hub_outgoing: dict[str, int] = {}
        connection_usage: dict[Connection, int] = {}

        for drone in self.drones:
            if drone.current_hub == self.map.end:
                continue

            if drone.path_index + 1 >= len(drone.path):
                continue

            current_hub = drone.current_hub
            next_hub_name = drone.path[drone.path_index + 1]
            next_hub = self.map.hubs[next_hub_name]
            connection = self.get_connection(current_hub, next_hub)

            if connection is None:
                raise ValueError(f"No connection between '{current_hub.name}'"
                    f" and  '{next_hub.name}'")

            if next_hub.zone == "blocked":
                continue

            used_connection = connection_usage.get(connection, 0)

            if (used_connection >= connection.max_link_capacity):
                continue

            current_next_hub_count = self.count_drones_on_hub(next_hub)

            incoming = hub_incoming.get(next_hub.name, 0)

            outgoing = hub_outgoing.get(next_hub.name, 0)

            future_count = (
                current_next_hub_count
                + incoming
                - outgoing
            )

            if (
                next_hub != self.map.end
                and future_count >= next_hub.max_drone
            ):
                continue

            planned_moves.append(
                (
                    drone,
                    next_hub,
                    connection
                )
            )

            connection_usage[connection] = (
                used_connection + 1
            )

            hub_incoming[next_hub.name] = (
                incoming + 1
            )

            hub_outgoing[current_hub.name] = (
                hub_outgoing.get(
                    current_hub.name,
                    0
                ) + 1
            )

        movements = []

        for drone, next_hub, _ in planned_moves:
            drone.current_hub = next_hub
            drone.path_index += 1

            movements.append(
                f"{self.get_color(next_hub.color)}"
                f"D{drone.id}-{next_hub.name}"
            )

        if movements:
            print(" ".join(movements) + Color.reset)

    def run(self) -> None:
        self.create_drones()

        while not self.all_drones_finished():
            self.turn += 1
            self.play_turn()
        pass

    
