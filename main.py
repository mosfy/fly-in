from src.classes import Map


def main():
    map = Map()
    map.load_config()
    map.print_map()
    print(map.shortest_path())


if __name__ == "__main__":
    main()