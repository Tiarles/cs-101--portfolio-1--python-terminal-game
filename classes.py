from functions import join_messages, check_is_position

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
    ship is placed in the battleship map.

    Raises:
        ValueError: _description_
        ValueError: _description_

    Returns:
        _type_: _description_
    """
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
            return self.get_all_position_vertical()
        elif self.orientation == "H":
            return self.get_all_position_horizontal()
        else:
            AttributeError("Orientation is invalid!")

    def get_all_position_vertical(self):
        """Get all the positions fill by the boat if is on the vertical."""
        # Calculate end value to check if the ship will overflow the board
        row_end_pos = self.row_start_pos + self.size - 1

        # print("self.size:", self.size)
        # print("self.row_start_pos:", self.row_start_pos)
        # print("row_end_pos:", row_end_pos)

        if self.row_start_pos == 0 or row_end_pos > 10:
            # raise ValueError("Cannot fit the ship in the board!")
            return None

        board_positions = []

        for i in range(self.size):
            board_positions.append(f"{self.col_start_pos_str}{(self.row_start_pos + i) % 10}")

        return board_positions

    def get_all_position_horizontal(self):
        """Get all the positions fill by the boat if is on the horizontal."""
        col_end_pos = self.col_start_pos + self.size - 1

        if self.col_start_pos == 0 or col_end_pos > 10:
            # raise ValueError("Cannot fit the ship in the board!")
            return None

        board_positions = []

        for i in range(self.size):
            # print((self.col_start_pos + i) % 10)
            col_current_pos = self.letters_dict[(self.col_start_pos + i) % 10]
            board_positions.append(f"{col_current_pos}{self.row_start_pos}")

        return board_positions

    def __repr__(self):
        name = self.name.strip()
        id = self.id
        return f"Ship {id} | '{name}'"


class Board:
    letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
    positions = [f"{l}{i}" for l in letters for i in range(10)]

    battleship_map_template = """
         A  B  C  D  E  F  G  H  I  J  
        ╔═════════════════════════════╗
      1 ║A1|B1|C1|D1|E1|F1|G1|H1|I1|J1║
      2 ║A2|B2|C2|D2|E2|F2|G2|H2|I2|J2║
      3 ║A3|B3|C3|D3|E3|F3|G3|H3|I3|J3║
      4 ║A4|B4|C4|D4|E4|F4|G4|H4|I4|J4║
      5 ║A5|B5|C5|D5|E5|F5|G5|H5|I5|J5║
      6 ║A6|B6|C6|D6|E6|F6|G6|H6|I6|J6║
      7 ║A7|B7|C7|D7|E7|F7|G7|H7|I7|J7║
      8 ║A8|B8|C8|D8|E8|F8|G8|H8|I8|J8║
      9 ║A9|B9|C9|D9|E9|F9|G9|H9|I9|J9║
     10 ║A0|B0|C0|D0|E0|F0|G0|H0|I0|J0║
        ╚═════════════════════════════╝"""

    def __init__(self):
        self.reset_board()
        self.attacks = {" 1": 0, " 2": 0, " 3": 0, " 4": 0, " 5": 0        }
        self.boats = []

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
        self.map_positions = {pos: "  " for pos in self.positions}
        self.map_attacks = {pos: " *" for pos in self.positions}

    def replace_white_spaces_with_water(self):
        """Replace "  " positions with "~~" for
        the start batlle board
        """
        for pos, value in self.map_positions.items():
            if value == "  ":
                self.map_positions[pos] = "~~"

    def get_board_map(self, hidden=False):
        # message = "    Current board map                  "
        message = ""
        battleship_map = self.battleship_map_template

        current_map = self.map_attacks if hidden else self.map_positions

        for pos, value in current_map.items():
            battleship_map = battleship_map.replace(pos, value)

        message += battleship_map
        return message

    def set_random_positions(self):
        import random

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

    def check_is_position(self, position):
        # Shared method used by Game and Board
        return check_is_position(position)        

    def attack_position(self, position: str, on_hidden=False):
        if not self.check_is_position(position):
            print(f"Warning: Position '{position}' invalid!")
            return False

        position = position.upper()
        if position.endswith("10"):
            position = f"{position[0]}0"

        # Get value at the position
        pos_value = self.map_positions[position]
        pos_value_attack = self.map_attacks[position]

        # Check if position was attacked already
        if pos_value_attack in [" X", " +"]:
            print("Warning: Position already hit! Try again.")
            return False

        if pos_value != "~~":
            self.attacks[pos_value] += 1
            print(self.attacks)
            attack_char = " +"
        else:
            attack_char = " X"
        
        print(f"Found at {position}:", pos_value)

        if on_hidden:
            # print(self.map_positions)
            self.map_attacks[position] = attack_char
        else:
            self.map_positions[position] = attack_char

        return True

    def __repr__(self):
        message_a = "    Current board map                  "
        message_a += self.get_board_map()

        message_b = "Ships list:\nNo | Name        | Size\n"

        for no in ships_dict:
            name, size = ships_dict[no]
            message_b += f"{no}  | {name} | {size}\n"

        return join_messages(message_a, message_b)
