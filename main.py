from classes import Ship, Board
import random
import functions
# from functions import join_messages, check_is_position
from constants import SCREEN_INTRO, SCREEN_SET_YOUR_BOARD, chosen_random, battleship_starts


class Game:
    # TODO: keeping texts here for now,
    # maybe will add an extra method for the
    # game texts.
    # intro = intro
    chosen_random = chosen_random
    battleship_starts = battleship_starts

    main_page_option = None

    def __init__(self, player_board, computer_board):
        self.player_board = player_board
        self.computer_board = computer_board

    def run(self):
        self.start_game()
        self.start_battle()

    def start_game(self):
        """Welcome page, select the start the game, and set the board."""
        main_page_option = None
        
        while main_page_option not in ["1", "3"]:  # Help ("2") calls back the main menu
            # First screen: Main Page (Menu options: 1 Start Game, 2 Help, and 3 Exit)
            print(SCREEN_INTRO)
            main_page_option = self.ask_and_validate_main_option_menu()

            if main_page_option == "1":
                question_is_random = self.ask_and_validade_random_or_manual()

                if question_is_random.upper() == "M":
                    print(SCREEN_SET_YOUR_BOARD)
                    game.ask_manual_board_setup()
                else:
                    player_board.set_random_positions()
                    print(game.chosen_random)
                    print(game.player_board)
            elif main_page_option == "2":
                print("Help Documentation")
                print("\n\n")
            else: # main_page_option == "3":
                print("Exiting the game. Come around another time!")
                import sys
                sys.exit()

    def start_battle(self):
        ### Start of the battle (WIP)
        
        # Random positions for the computer
        computer_board.set_random_positions()

        self.player_board.replace_white_spaces_with_water()
        self.computer_board.replace_white_spaces_with_water()

        print("\nFinal player board:")
        print(player_board)

        input("The game will start. Press 'Enter' key to continue...")
        print("\n")

        # Initial board print
        print(game.battleship_starts)
        print(game)

    def ask_and_validate_main_option_menu(self):
        """Question asked to the user for input.
        After the TEXT_INTRO:
            "Select option: "
        
        Returns:
            string: Option selected by the user:
                "1" - Start Game
                "2" - Help
                "3" - Exit
        """

        option = input("Select option: ")

        while option not in ["1", "2", "3"]:
            option = input(f"Option {option} is invalid! Select another option: ")
        return option

    def ask_and_validade_random_or_manual(self):
        """
        Question asked to the user for input about 
        setting the battleboard.

        Returns:
            string: Option selected by the user:
                "M" - manual setting
                "R" - random setting
                
        """
        question_is_random = input("Place ships manually or randomly? (m/r) ").upper()
                
        while question_is_random.upper() not in ["M", "R"]:
            print("Warning: Invalid option! Try again.")
            question_is_random = input("Place ships manually or randomly? (m/r) ").upper()
        return question_is_random

    def ask_manual_board_setup(self):
        # List of boats that are still available for placement
        boats = ["1", "2", "3", "4", "5"]

        prev_message = ""

        while len(boats) > 0:
            print(self.player_board)
            print("=======================")
            print(prev_message)

            ship_num = input(f"Place your ships. Select ship number {boats}: ")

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
