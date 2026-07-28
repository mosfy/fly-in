from .color_enum import Color
from .connection import Connection

class Hub():
    def __init__(self) -> None:
        self.name: str = "" 
        self.cord: tuple[int, int] = 0,0
        self.color: Color = None
        self.zone: str = "normal"
        self.max_drone: int = 1
        self.connection: list[Connection] = []
        
    def generate_hub(self, value: str) -> None:
        value = value.replace("[", "").replace("]", "")
        parts = value.split()

        self.name = parts[0]
        self.cord = (int(parts[1]), int(parts[2]))
        for part in parts:
            if part.startswith("zone="):
                _, zone =part.split("=",1)
                self.zone = zone
            if part.startswith("color="):
                _, color = part.split("=",1)
                self.color = color.lower()
            if part.startswith("max_drones="):
                try:
                    _, max_drone = part.split("=",1)
                    self.max_drone = int(max_drone)
                except ValueError as e:
                    print(e)
                    
    def conexion_hub(self, hub: "Hub", max_link_capacity: int = 1) -> None:
        connection = Connection(self, hub, max_link_capacity)
        self.connection.append(connection)
        hub.connection.append(connection)
    
            
        
        