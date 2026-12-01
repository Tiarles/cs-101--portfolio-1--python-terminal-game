import sys
import random
from classes import Ship, Board
import functions

from constants import SCREEN_INTRO, SCREEN_SET_YOUR_BOARD,\
    SCREEN_CHOSEN_RANDOM, SCREEN_BATTLESHIP_START, SCREEN_DIV_SCORE_FORMAT,\
    SCREEN_PLAYER_DIVISION, SCREEN_PLAYER_TURN, SCREEN_COMPUTER_TURN,\
    SCREEN_DIV_THE_WINNER, SCREEN_DIV_PLAYER, SCREEN_DIV_COMPUTER


class Game:
    main_page_option = None

    def __init__(self):
        self.player_board = Board("Player")
        self.computer_board = Board("Computer")
        self.winner = None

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
                    self.player_board.set_random_positions()
                    print(SCREEN_CHOSEN_RANDOM)
            elif main_page_option == "2":
                print("Help Documentation")
                print("\n\n")
            else: # main_page_option == "3":
                print("Exiting the game. Come around another time!")
                sys.exit()

    def start_battle(self):
        """Looping that runs until the game have a winner."""

        # Random positions for the computer
        self.computer_board.set_random_positions()

        self.player_board.replace_white_spaces_with_water()
        self.computer_board.replace_white_spaces_with_water()

        print("\nFinal player board:")
        print(self.player_board)

        input("The game will start. Press 'Enter' key to continue...")
        print("\n")

        # Random player is chosen
        current_player = "Player"
        print("Who starts is you!")

        # DEV FOR TESTING WINNING MECHANISM
        print("DEV DEV DEV DEV DEV")
        print(game.computer_board)
        print("DEV DEV DEV DEV DEV")

        print(SCREEN_BATTLESHIP_START)
        round_num = 0
        while not game.have_winner():
            if current_player == "Player":
                print(SCREEN_PLAYER_DIVISION)
                print(f"Round: {round_num}")
                print(SCREEN_PLAYER_TURN)
                print(game)
                success = False
                while not success:
                    attack_pos = input("Enter a position to attack: ")
                    success = self.computer_board.attack_position(attack_pos, current_player)
                round_num += 1
                current_player = "Computer"
            else:
                print(SCREEN_COMPUTER_TURN)
                success = False
                while not success:
                    attack_pos = random.choice(Board.positions)
                    success = self.player_board.attack_position(attack_pos, current_player)
                round_num += 1                    
                current_player = "Player"

        print(SCREEN_PLAYER_DIVISION)
        print(SCREEN_DIV_THE_WINNER)

        if self.winner == "Player":
            print(SCREEN_DIV_PLAYER)
        else:
            print(SCREEN_DIV_COMPUTER)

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
            # Check if the start position (column and row) entered by the user is valid
            if not functions.check_is_position(start_pos):
                continue

            orientation = input("Select orientation (H/V): ")
            # Check if the orientation entered by the user is valid
            if not self.check_is_orientation(orientation):
                continue

            ship = Ship(ship_num, start_pos, orientation)
            # print("ship:", ship)
            success = self.player_board.add_ship_on_the_board(ship)

            if success:
                boats.remove(ship_num)
                prev_message = f"{ship} added successfully!"
            else:
                prev_message = f"Warning: {ship} failed to be added! {ship.get_all_position()}"

    def check_is_orientation(self, orientation):
        if orientation.upper() not in ["H", "V"]:
            print(f"Warning: Orientation '{orientation}' invalid, please try again!")
            return False
        else:
            return True

    def have_winner(self):
        player_lost = \
            self.player_board.attacks[" 1"] == 5 and \
            self.player_board.attacks[" 2"] == 4 and \
            self.player_board.attacks[" 3"] == 3 and \
            self.player_board.attacks[" 4"] == 3 and \
            self.player_board.attacks[" 5"] == 2

        computer_lost = \
            self.computer_board.attacks[" 1"] == 5 and \
            self.computer_board.attacks[" 2"] == 4 and \
            self.computer_board.attacks[" 3"] == 3 and \
            self.computer_board.attacks[" 4"] == 3 and \
            self.computer_board.attacks[" 5"] == 2

        if computer_lost:
            self.winner = self.player_board.name
        elif player_lost:
            self.winner = self.computer_board.name

        return player_lost or computer_lost

    def __repr__(self):
        message_a = "    Player board                  "
        message_a += self.player_board.get_board_map()
        message_b = "    Computer board                "
        message_b += self.computer_board.get_board_map(hidden=True)
        message_c = SCREEN_DIV_SCORE_FORMAT.format(
            p1=self.player_board.attacks[" 1"], c1=self.computer_board.attacks[" 1"],
            p2=self.player_board.attacks[" 2"], c2=self.computer_board.attacks[" 2"],
            p3=self.player_board.attacks[" 3"], c3=self.computer_board.attacks[" 3"],
            p4=self.player_board.attacks[" 4"], c4=self.computer_board.attacks[" 4"],
            p5=self.player_board.attacks[" 5"], c5=self.computer_board.attacks[" 5"]
        )
        message_ab = functions.join_messages(message_a, message_b, divider="")
        return functions.join_messages(message_ab, message_c)


# MAIN PROGRAM

game = Game()
game.run()
