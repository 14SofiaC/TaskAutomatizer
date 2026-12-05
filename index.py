from src.functions.gui import menu
import argparse

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Task Automatizer - Organize your files easily.')
    parser.add_argument('--path', type=str, help='Path to the folder to organize.')
    parser.add_argument('--simulate', action='store_true', help='Run the program in simulation mode without moving files.')
    args = parser.parse_args()
    if args.path:
        from src.functions.functions import organize
        organize(args.path, args.simulate)
    else:
        menu()