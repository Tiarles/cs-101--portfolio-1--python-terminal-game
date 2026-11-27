from classes import Ship, Board
import random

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

    def __init__(self, player_board, computer_board):
        self.player_board = player_board
        self.computer_board = computer_board

    def start_game(self):
        print(self.intro)

        option = input("Select option: ")

        while option not in ["1", "2", "3"]:
            option = input(f"Option {option} is invalid! Select another option: ")

        self.main_page_option = option

    def set_board_manual(self):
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
        boats = ["1", "2", "3", "4", "5"]

        prev_message = ""

        while len(boats) > 0:
            print(self.player_board)
            print("=======================")
            print(prev_message)

            ship_num = input(f"Place your ships. Select ship number {boats}: ")
            
            # TODO: Add a blank __init__ for ship and create 
            #   methods to validate this option
            # Check if ship_number entered by the user is valid
            if ship_num not in boats:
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
                boats.remove(ship_num)
                prev_message = f"{ship} added successfully!"
            else:
                prev_message = f"Warning: {ship} failed to be added! {ship.get_all_position()}"

        print("\nFinal player board:")
        print(self.player_board)

    # TODO: Instead of player and computer boards, create ...
    #   add_boards(self, player_board, computer_board)

    # def add_player_board(self, player_board: Board):
    #     self.player_board = player_board

    # def add_computer_board(self, computer_board: Board):
    #     self.computer_board = computer_board

    def set_random_positions(self, board: Board):
        boat = 1
        while boat < 5+1:
            rand_letter = random.choice(["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"])
            rand_number = random.choice([f"{num}" for num in range(1, 11)])
            rand_start_pos = f"{rand_letter}{rand_number}"
            rand_orientation = random.choice(["H", "V"])

            ship = Ship(f"{boat}", rand_start_pos, rand_orientation)

            success = board.add_ship_on_the_board(ship)
            if success:
                boat += 1

    def __repr__(self):
        message_a = self.player_board.get_board_map()
        message_b = self.computer_board.get_board_map(hidden=True)
        return join_messages(message_a, message_b)

player_board = Board()
computer_board = Board()

game = Game(player_board, computer_board)



# game.add_player_board(player_board)
# game.add_computer_board(computer_board)

game.start_game()
# print("Selected option:", game.main_page_option)

question_is_random = input("Place ships manually or randomly? (m/r) ").upper()

while question_is_random.upper() not in ["M", "R"]:
    print("Warning: Invalid option! Try again.")
    question_is_random = input("Place ships manually or randomly? (m/r) ").upper()

if question_is_random.upper() == "M":
    game.set_board_manual()
else:
    game.set_random_positions(player_board)
    print(game.player_board)

input("The game will start. Press 'Enter' key to continue...")

game.set_random_positions(computer_board)

from functions import join_messages

print(game)
