class Ship:
    ships_dict = {
    #   No.   Class of ship  Size
        "1": ("Carrier    ", 5),
        "2": ("Battleship ", 4),
        "3": ("Destroyer  ", 3),
        "4": ("Submarine  ", 3),
        "5": ("Patrol Boat", 2)
    }
    letters_dict = {
        1: 'A', 2: 'B', 3: 'C', 4: 'D',  5: 'E',
        6: 'F', 7: 'G', 8: 'H', 9: 'I',  0: 'J'
    }
    letters_dict_rev = {
        'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5,
        'F': 6, 'G': 7, 'H': 8, 'I': 9, 'J': 10
    }

    def __init__(self, ship_num, start_pos, ship_orient):
        self.col_start_pos_str = start_pos[0]  # A
        self.row_start_pos = int(start_pos[1])  # 1

        self.col_start_pos = self.letters_dict_rev[start_pos[0]]  
        self.name, self.size = self.ships_dict[ship_num]
        self.id = int(ship_num)

        self.orientation = ship_orient.upper()

    def get_all_position(self):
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

        if row_end_pos > 10:
            raise ValueError("Cannot fit the ship in the board!")

        board_positions = []

        for i in range(self.size):
            board_positions.append(f"{self.col_start_pos_str}{(self.row_start_pos + i) % 10}")

        return board_positions

    def get_all_position_horizontal(self):
        """Get all the positions fill by the boat if is on the horizontal."""
        col_end_pos = self.col_start_pos + self.size - 1

        if col_end_pos > 10:
            raise ValueError("Cannot fit the ship in the board!")

        board_positions = []

        for i in range(self.size):
            # print((self.col_start_pos + i) % 10)
            col_current_pos = self.letters_dict[(self.col_start_pos + i) % 10]
            board_positions.append(f"{col_current_pos}{self.row_start_pos}")

        return board_positions
