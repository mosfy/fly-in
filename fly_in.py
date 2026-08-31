from src.classes import Map
from src.classes.simulation import Simulation


def main() -> None:
    try:
        map: Map = Map()

        map.load_config()
        map.print_map()

        simulation: Simulation = Simulation(map)
        simulation.run()

    except Exception as e:
        print(e)
        return


if __name__ == "__main__":
    main()