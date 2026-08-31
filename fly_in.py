from src.classes import Simulation
from src.classes import Map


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
