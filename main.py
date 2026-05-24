from src.classes import Map
import sys


def main():
    """Create the map, load configuration from the command line file, and print it."""
    map = Map()
    map.load_config()
    map.print_map()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
        sys.exit()