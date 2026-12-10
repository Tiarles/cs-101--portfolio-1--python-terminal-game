"""Stores the classes Ship, Board, and Game.
Game makes instances of Board class,
Board class makes instances of Ship class."""
import sys
import random
import functions
from constants import (SCREEN_INTRO, SCREEN_SET_YOUR_BOARD,
    SCREEN_CHOSEN_RANDOM, SCREEN_BATTLESHIP_START,
    SCREEN_DIV_SCORE_FORMAT, SCREEN_BOARD_FORMAT,
    SCREEN_PLAYER_DIVISION, SCREEN_DIV_ROUND_FMT,
    SCREEN_PLAYER_TURN, SCREEN_COMPUTER_TURN,
    SCREEN_DIV_THE_WINNER, SCREEN_DIV_PLAYER,
    SCREEN_DIV_COMPUTER, SCREEN_HELP
)

ships_dict = {
#   No.   Class of ship  Size
    "1": ("Carrier    ", 5),
    "2": ("Battleship ", 4),
    "3": ("Destroyer  ", 3),
    "4": ("Submarine  ", 3),
    "5": ("Patrol Boat", 2)
}

class Ship:
    """Stores ships data, like size, name, positions occupied,
    orientation and methods to comunicate to board where the
    ship is placed in the battleship map."""
    letters_dict = {
        1: 'A', 2: 'B', 3: 'C', 4: 'D',  5: 'E',
        6: 'F', 7: 'G', 8: 'H', 9: 'I',  0: 'J'
    }
    letters_dict_rev = {
        'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5,
        'F': 6, 'G': 7, 'H': 8, 'I': 9, 'J': 0
    }

    def __init__(self, ship_num: str, start_pos: str, ship_orient: str):
        # eg. of start_pos = "A10", "F5", "E9", ...

        self.col_start_pos_str = start_pos[0].upper()

        # Statement to catch the X10 positions
        if start_pos.endswith("10"):
            self.row_start_pos = 0
        else:
            self.row_start_pos = int(start_pos[1])

        self.col_start_pos = self.letters_dict_rev[self.col_start_pos_str]
        self.name, self.size = ships_dict[ship_num]
        self.id = int(ship_num)

        self.orientation = ship_orient.upper()

    def get_all_position(self):
        """Return the board postions on the board dependent 
        of orientation."""
        if self.orientation == "V":
            positions = self.get_all_position_vertical()
        else:  # self.orientation == "H":
            positions = self.get_all_position_horizontal()

        return positions
    def get_all_position_vertical(self):
        """Get all the positions fill by the boat if is on the vertical."""
        # Calculate end value to check if the ship will overflow the board
        row_end_pos = self.row_start_pos + self.size - 1

        if self.row_start_pos == 0 or row_end_pos > 10:
            return None

        board_positions = []

        for i in range(self.size):
            board_positions.append(f"{self.col_start_pos_str}{(self.row_start_pos + i) % 10}")

        return board_positions

    def get_all_position_horizontal(self):
        """Get all the positions fill by the boat if is on the horizontal."""
        col_end_pos = self.col_start_pos + self.size - 1

        if self.col_start_pos == 0 or col_end_pos > 10:
            return None

        board_positions = []

        for i in range(self.size):
            col_current_pos = self.letters_dict[(self.col_start_pos + i) % 10]
            board_positions.append(f"{col_current_pos}{self.row_start_pos}")

        return board_positions

    def __repr__(self):
        name = self.name.strip()

        return f"Ship {self.id} | '{name}'"


class Board:
    """Implements the methods for adding ships and other board
    manipulations for a single player."""
    letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
    positions = [f"{l}{i}" for l in letters for i in range(10)]

    battleship_map_template = SCREEN_BOARD_FORMAT

    def __init__(self, name):
        self.reset_board()
        self.attacks = {" 1": 0, " 2": 0, " 3": 0, " 4": 0, " 5": 0}
        self.boats = []
        self.name = name

    def add_ship_on_the_board(self, ship):
        """Returns True if the ship adding can be done succesfully,
        otherwise False."""

        # If any positions don't exist, this function fails
        if ship.get_all_position() is None:
            return False

        # If a position is already ocuppied, this function fails
        for position in ship.get_all_position():
            if self.map_positions[position] != "  ":
                return False

        for position in ship.get_all_position():
            self.map_positions[position] = f" {ship.id}"

        self.boats.append(ship)

        return True

    def reset_board(self):
        """Clear all the board positions."""
        self.map_positions = {pos: "  " for pos in self.positions}

    def replace_white_spaces_with_water(self):
        """Replace "  " positions with "~~" for
        the start batlle board
        """
        for pos, value in self.map_positions.items():
            if value == "  ":
                self.map_positions[pos] = "~~"

    def get_board_map(self, hidden=False):
        """Function created for the Game class printing, to join the
        two boards together ('Player' and 'Computer')."""
        message = ""
        battleship_map = self.battleship_map_template

        current_map = self.map_positions
        for pos, value in current_map.items():
            if hidden and (value in [" 1", " 2", " 3", " 4", " 5", "  ", "~~"]):
                value = " ."
            battleship_map = battleship_map.replace(pos, value)

        message += battleship_map
        return message

    def set_random_positions(self):
        """Used to set the ships on board for the 'Computer', and
        'Player' when random placement is chosen."""
        boat = 1
        while boat < 5+1:
            rand_letter = random.choice(["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"])
            rand_number = random.choice([f"{num}" for num in range(1, 11)])
            rand_start_pos = f"{rand_letter}{rand_number}"
            rand_orientation = random.choice(["H", "V"])

            ship = Ship(f"{boat}", rand_start_pos, rand_orientation)

            success = self.add_ship_on_the_board(ship)
            if success:
                boat += 1

    def attack_position(self, position, player):
        """During battle this method checks the input, the board,
        and update the board."""
        if not functions.check_is_position(position):
            print(f"Warning: Position '{position}' invalid!")
            return False

        position = position.upper()
        if position.endswith("10"):
            position = f"{position[0]}0"

        # Get value at the position
        pos_value = self.map_positions[position]

        # Check if position was attacked already
        if pos_value in [" X", " +"]:
            print("Warning: Position already hit! Try again.")
            return False

        if pos_value not in[" X", " +", "~~"] :
            self.attacks[pos_value] += 1
            attack_char = " +"
        else:
            attack_char = " X"

        print( "+-+-+-+-+-+-+-+-+-+-+-+-+-")
        print(f"'{player}' hit at {position}:", pos_value)
        print( "+-+-+-+-+-+-+-+-+-+-+-+-+-")

        self.map_positions[position] = attack_char

        return True

    def __repr__(self):
        message_a = "    Current board map             "
        message_a += self.get_board_map()

        message_b = "Ships list:\nNo | Name        | Size\n"

        for num, ship_data in ships_dict.items():
            name, size = ship_data
            message_b += f"{num}  | {name} | {size}\n"

        return functions.join_messages(message_a, message_b)


class Game:
    """Battleship class, most of the screen print, user inputs and
    the game steps are implemented in this class."""
    main_page_option = None

    def __init__(self):
        self.player_board = Board("Player")
        self.computer_board = Board("Computer")
        self.winner = None

    def run(self):
        """Method the calls the game sections start and battle."""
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
                    self.ask_manual_board_setup()
                else:
                    self.player_board.set_random_positions()
                    print(SCREEN_CHOSEN_RANDOM)
            elif main_page_option == "2":
                print(SCREEN_HELP)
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

        print(SCREEN_BATTLESHIP_START)
        round_num = 1
        while not self.have_winner():
        # self.winner = "Player"
        # while not True:
            if current_player == "Player":
                print(SCREEN_PLAYER_DIVISION)
                print(SCREEN_DIV_ROUND_FMT.format(round_num=round_num))
                print(SCREEN_PLAYER_TURN)
                print(self)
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
        """When manual placement is chosen by the 'Player' this 
        method calls the user inputs for adding the Ships on the Board."""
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
        """Check if orientation entered by the user is valid."""
        if orientation.upper() not in ["H", "V"]:
            print(f"Warning: Orientation '{orientation}' invalid, please try again!")
            return False

        return True

    def have_winner(self):
        """Method used to finish the game, returns True when all the ships are destroyed."""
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
