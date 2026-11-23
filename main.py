class Board:
    intro = """
+-+-+-+-+-+-+-+-+-+-+
|B|a|t|t|l|e|s|h|i|p|
+-+-+-+-+-+-+-+-+-+-+

[1] Start game
[2] Help
[3] Exit
"""
    
    battleship_map_new = """
         A B C D E F G H I J
        ╔═══════════════════╗
      1 ║ │ │ │ │ │ │ │ │ │ ║
      2 ║ │ │ │ │ │ │ │ │ │ ║
      3 ║ │ │ │ │ │ │ │ │ │ ║
      4 ║ │ │ │ │ │ │ │ │ │ ║
      5 ║ │ │ │ │ │ │ │ │ │ ║
      6 ║ │ │ │ │ │ │ │ │ │ ║
      7 ║ │ │ │ │ │ │ │ │ │ ║
      8 ║ │ │ │ │ │ │ │ │ │ ║
      9 ║ │ │ │ │ │ │ │ │ │ ║
     10 ║ │ │ │ │ │ │ │ │ │ ║
        ╚═══════════════════╝
    """
    # battleship_map_new_2 = """
    #      A   B   C   D   E   F   G   H   I   J  
    #    ┌───╦───╦───╦───╦───╦───╦───╦───┬───┬───┐
    #  1 │ ▲ │   │   │   │   │   │   │   │   │   │
    #    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
    #  2 │ X │   │   │   │   │   │   │   │   │   │
    #    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
    #  3 │ X │   │   │   │   │   │   │   │   │   │
    #    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
    #  4 │ X │   │   │   │   │   │   │   │   │   │
    #    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
    #  5 │ X │   │   │   │   │   │   │   │   │   │
    #    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
    #  6 │   │   │   │   │   │   │   │   │   │   │
    #    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
    #  7 │   │   │   │   │   │   │   │   │   │   │
    #    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
    #  8 │   │   │   │   │   │   │   │   │   │   │
    #    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
    #  9 │   │   │   │   │   │   │   │   │   │   │
    #    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
    # 10 │   │   │   │   │   │   │   │   │   │   │
    #    └───╩───╩───╩───╩───╩───╩───╩───╩───╩───┘
    # """

    # battleship_map_new_3 = """
    #      A   B   C   D   E   F   G   H   I   J  
    #    ┌───╦───╦───╦───╦───╦───╦───╦───╦───╦───┐
    #  1 ║ ▲ ║   ║   ║   ║   ║   ║   ║   ║   ║   ║
    #    ╠───╬───╬───╬───╬───╬───╬───╬───╬───╬───┤
    #  2 ║ X ║   ║   ║   ║   ║   ║   ║   ║   ║   ║
    #    ╠───╬───╬───╬───╬───╬───╬───╬───╬───╬───┤
    #  3 ║ X ║   ║   ║   ║   ║   ║   ║   ║   ║   ║
    #    ╠───╬───╬───╬───╬───╬───╬───╬───╬───╬───┤
    #  4 ║ X ║   ║   ║   ║   ║   ║   ║   ║   ║   ║
    #    ╠───╬───╬───╬───╬───╬───╬───╬───╬───╬───┤
    #  5 ║ X ║   ║   ║   ║   ║   ║   ║   ║   ║   ║
    #    ╠───╬───╬───╬───╬───╬───╬───╬───╬───╬───┤
    #  6 ║   ║   ║   ║   ║   ║   ║   ║   ║   ║   ║
    #    ╠───╬───╬───╬───╬───╬───╬───╬───╬───╬───┤
    #  7 ║   ║   ║   ║   ║   ║   ║   ║   ║   ║   ║
    #    ╠───╬───╬───╬───╬───╬───╬───╬───╬───╬───┤
    #  8 ║   ║   ║   ║   ║   ║   ║   ║   ║   ║   ║
    #    ╠───╬───╬───╬───╬───╬───╬───╬───╬───╬───┤
    #  9 ║   ║   ║   ║   ║   ║   ║   ║   ║   ║   ║
    #    ╠───╬───╬───╬───╬───╬───╬───╬───╬───╬───┤
    # 10 ║   ║   ║   ║   ║   ║   ║   ║   ║   ║   ║
    #    └───╩───╩───╩───╩───╩───╩───╩───╩───╩───┘
    # """
    def __init__(self):
        self.battleship_map = self.battleship_map_new

    def reset_board(self):
        self.battleship_map = self.battleship_map_new

    def start_game(self):
        print(self.intro)

        option = input("Select option: ")

        while option not in ["1", "2", "3"]:
            option = input(f"Option {option} is invalid! Select another option: ")

        return option

    def show_map(self):
        print("\nCurrent board map")
        print(self.battleship_map)

    def show_ships_list(self):
        # Ships to be placed: 
        ships_dict = {
        #   No.   Class of ship  Size
            "1": ("Carrier    ", 5),
            "2": ("Battleship ", 4),
            "3": ("Destroyer  ", 3),
            "4": ("Submarine  ", 3),
            "5": ("Patrol Boat", 2)
        }

        print("Ships list:\nNo | Name        | Size")

        for no in ships_dict:
            name, size = ships_dict[no]
            print(f"{no}  | {name} | {size}")


board = Board()
option = board.start_game()
print("Selected option:", option)

if option == "1":
    board.reset_board()
    board.show_map()
    board.show_ships_list()

    

    ship_num = input("Place your ships. Select ship number (1-5): ")
    start_point = input("Select starting point (eg. A2): ")
    orientation = input("Select orientation (h/v): ")
    
    print("ship_num:", ship_num)
    print("start_point:", start_point)
    print("orientation:", orientation)


elif option == "3":
    print("Exiting the game. Come around another time!")
    import sys
    sys.exit()

