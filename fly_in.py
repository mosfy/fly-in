from src.classes import Simulation
from src.classes import Map


def main() -> None:
    """Load the map and start the main simulation."""
    try:
        map: Map = Map()

        map.load_config()

        simulation: Simulation = Simulation(map)
        simulation.run()

    except Exception as e:
        print(e)
        return


if __name__ == "__main__":
    main()
