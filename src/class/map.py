from hub import Hub
import sys 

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
            raise Exception("before put your start_hub you MUST have the number of drone...")
        try:
            name = value.split()[0]
            self.start = Hub.generate_hub(value)
            self.hubs[name] = self.start
        except Exception as e:
            print(e)
            
    def parse_end_hub(self, value: str) -> None:
        if not self.nb_drone:
            raise Exception("before put your end_hub you MUST have the number of drone...")
        if not self.start:
            raise Exception("before put your end_hub you MUST have an start_hub...")
        try:
            name = value.split()[0]
            self.end = Hub.generate_hub(value)
            self.hubs[name] = self.end
        except Exception as e:
            print(e)
            
    def parse_hub(self, value: str) -> None:
        if not self.start:
            raise Exception("before put your hub you MUST have an start_hub...")
        if not self.nb_drone:
            raise Exception("before put your hub you MUST have the number of drone...")
        try:
            name = value.split()[0]
            self.hubs[name] = Hub.generate_hub(value)
        except Exception as e:
            print(e)


    def parse_connection(self, value: str) -> None:
        
    
    def load_config(self) -> None:
        with open(sys.argv[1], "r") as f:
                contenu = f.read()
                for line in contenu.strip():
                    if line.startswith("#"):
                        pass
                    key, value = line.split(":")
                    if key == "nb_drone":
                        self.parse_nb_drones(value)
                    if key == "start_hub":
                        self.start = Hub.generate_hub(value)
                    if key == "hub":
                        self.parse_hub(value)
                    if key == "connection":
                        self.parse_connection(value)
                        
                    
