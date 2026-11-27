from classes import Ship, Board

# ships_dict = {
# #   No.   Class of ship  Size
#     "1": ("Carrier    ", 5),
#     "2": ("Battleship ", 4),
#     "3": ("Destroyer  ", 3),
#     "4": ("Submarine  ", 3),
#     "5": ("Patrol Boat", 2)
# }


class Game:
    intro = """
    +-+-+-+-+-+-+-+-+-+-+
    |B|a|t|t|l|e|s|h|i|p|
    +-+-+-+-+-+-+-+-+-+-+

    [1] Start game
    [2] Help
    [3] Exit
    """

    main_page_option = None

    def __init__(self):
        self.player_board = None
        self.computer_board = None

    def start_game(self):
        print(self.intro)

        option = input("Select option: ")

        while option not in ["1", "2", "3"]:
            option = input(f"Option {option} is invalid! Select another option: ")

        self.main_page_option = option

    def get_start_game_option(self):
        if self.main_page_option == "1":
            self.setup_player_board()
        elif self.main_page_option == "2":
            pass
        elif self.main_page_option == "3":
            print("Exiting the game. Come around another time!")
            import sys
            sys.exit()

    def setup_player_board(self):
        # List of boats that are still available for placement
        boats = [1, 2, 3, 4, 5]

        prev_message = ""

        while len(boats) > 0:
            print(self.player_board)
            print("=======================")
            print(prev_message)

            ship_num = input(f"Place your ships. Select ship number {boats}: ")
            
            # TODO: Add a blank __init__ for ship and create 
            #   methods to validate this option
            # Check if ship_number entered by the user is valid
            if int(ship_num) not in boats:
                prev_message = f"Warning: Ship number '{ship_num}' invalid, please try again!"
                continue
            
            
            start_pos = input("Select starting point (eg. A2): ")
            
            # TODO: Add a blank __init__ for ship and create 
            #   methods to validate this option
            # Check if the start position (column and row) entered by the user is valid
            if start_pos[0].upper() not in self.player_board.letters:
                prev_message = f"Warning: Column position '{start_pos[0]}' invalid, please try again!"
                continue

            if start_pos[1:] not in [f"{i}" for i in range(1, 11)]:
                prev_message = f"Warning: Row position '{start_pos[1:]}' invalid, please try again!"
                continue

            orientation = input("Select orientation (H/V): ")
            
            # TODO: Add a blank __init__ for ship and create 
            #   methods to validate this option
            # Check if the orientation entered by the user is valid
            if orientation.upper() not in ["H", "V"]:
                prev_message = f"Warning: Orientation '{orientation}' invalid, please try again!"
                continue

            ship = Ship(ship_num, start_pos, orientation)
            success = self.player_board.add_ship_on_the_board(ship)

            if success:
                boats.remove(ship.id)
                prev_message = f"{ship} added successfully!"
            else:
                prev_message = f"Warning: {ship} failed to be added! {ship.get_all_position()}"

        print("\nFinal player board:")
        print(self.player_board)

    # TODO: Instead of player and computer boards, create ...
    #   add_boards(self, player_board, computer_board)

    def add_player_board(self, player_board: Board):
        self.player_board = player_board
    
    def add_computer_board(self, computer_board: Board):
        # self.computer_board = computer_board
        pass


game = Game()
player_board = Board()
game.add_player_board(player_board)
# game.add_computer_board = computer_board


game.start_game()
print("Selected option:", game.main_page_option)
game.get_start_game_option()


def set_game_start(board):
    # List of boats that are still available for placement
    boats = [1, 2, 3, 4, 5]
    board.reset_board()
    prev_message = ""

    while len(boats) > 0:
        print(board)
        print("=======================")
        print(prev_message)
        # board.show_map()
        # board.show_ships_list()

        # red_text = lambda text: f"\033[31m{text}\033[0m"
        # green_text = lambda text: f"\033[92m{text}\033[0m"
        # def prGreen(s): print("\033[92m {}\033[00m".format(s))
    
        # print(red_text("Red text"))
        # print(green_text("Green text"))

        ship_num = input(f"Place your ships. Select ship number {boats}: ")
        start_pos = input("Select starting point (eg. A2): ")
        orientation = input("Select orientation (H/V): ")

        ship = Ship(ship_num, start_pos, orientation)
        success = board.add_ship_on_the_board(ship)
        # print(ship)
        if success:
            boats.remove(ship.id)
            prev_message = f"{ship} added successfully!"
        else:
            prev_message = f"{ship} failed to be added! {ship.get_all_position()}"

set_game_start(board)


