
# ships_dict = {
# #   No.   Class of ship  Size
#     "1": ("Carrier    ", 5),
#     "2": ("Battleship ", 4),
#     "3": ("Destroyer  ", 3),
#     "4": ("Submarine  ", 3),
#     "5": ("Patrol Boat", 2)
# }

battleship_map_new = """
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
        ╚═════════════════════════════╝
"""

red_text       = lambda text: f"\033[31m{text}\033[0m"
green_text     = lambda text: f"\033[92m{text}\033[0m"
yellow_text    = lambda text: f"\033[93m{text}\033[00m"
purple_text    = lambda text: f"\033[95m{text}\033[00m"
cyan_text      = lambda text: f"\033[96m{text}\033[00m"
lightgrey_text = lambda text: f"\033[97m{text}\033[00m"


letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
# letters_dict = {(value+1): letter for value, letter in enumerate(letters)}
# letters_dict_rev = {letter: (value+1)  for value, letter in enumerate(letters)}
# print(letters_dict, "\n")

all_pos = [f"{l}{i}" for l in letters for i in range(10)]
# print(all_pos)

battleship_map = battleship_map_new

all_pos_dict = {pos: "  " for pos in all_pos}

# A2 - 1_5 - H
# Adding boat to the row [A2 - B2 - C2 - D2 - E2]
all_pos_dict["A2"] = green_text(" 1")
all_pos_dict["B2"] = green_text(" 1")
all_pos_dict["C2"] = green_text(" 1")
all_pos_dict["D2"] = green_text(" 1")
all_pos_dict["E2"] = green_text(" 1")


start_pos = "A2"
ship_num = "1"
ship_orient = "H"


# class Ship:
#     letters_dict = {
#         1: 'A', 2: 'B', 3: 'C', 4: 'D',  5: 'E',
#         6: 'F', 7: 'G', 8: 'H', 9: 'I', 10: 'J'
#     }
#     letters_dict_rev = {
#         'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5,
#         'F': 6, 'G': 7, 'H': 8, 'I': 9, 'J': 10
#     }

#     def __init__(self, ship_num, start_pos, ship_orient):
#         self.col_start_pos_str = start_pos[0]  # A
#         self.row_start_pos = int(start_pos[1])  # 1

#         self.col_start_pos = letters_dict_rev[start_pos[0]]  
#         self.name, self.size = ships_dict[ship_num]
#         self.orientation = ship_orient.upper()

#     def get_all_position(self):
#         if self.orientation == "V":
#             return self.get_all_position_vertical()
#         elif self.orientation == "H":
#             return self.get_all_position_horizontal()
#         else:
#             AttributeError("Orientation is invalid!")

#     def get_all_position_vertical(self):
#         """Get all the positions fill by the boat if is on the vertical."""
#         # Calculate end value to check if the ship will overflow the board
#         row_end_pos = self.row_start_pos + self.size

#         if row_end_pos > 10:
#             raise ValueError("Cannot fit the ship in the board!")

#         board_positions = []

#         for i in range(self.size):
#             board_positions.append(f"{self.col_start_pos_str}{(self.row_start_pos + i) % 10}")

#         return board_positions

#     def get_all_position_horizontal(self):
#         """Get all the positions fill by the boat if is on the horizontal."""
#         col_end_pos = self.col_start_pos + self.size

#         if col_end_pos > 10:
#             raise ValueError("Cannot fit the ship in the board!")

#         board_positions = []

#         for i in range(self.size):
#             board_positions.append(f"{letters_dict[(self.col_start_pos + i) % 10] }{self.row_start_pos}")

#         return board_positions

from classes import Ship

ship1 = Ship(ship_num, start_pos, ship_orient)
print("ship1:", ship1.get_all_position())



if ship_orient.upper() == "V":
    board_positions = get_vertical_positions(start_pos, ship_num)
    print("board_positions:", board_positions)

elif ship_orient.upper() == "H":
    # ship_name, ship_size = ships_dict[ship_num]

    # col_start_pos_str = start_pos[0]
    # col_start_pos = letters_dict_rev[col_start_pos_str]
    # row_start_pos = int(start_pos[1])
    # # row_end_pos = row_start_pos + ship_size
    # col_end_pos = col_start_pos + ship_size
    
    # if col_end_pos > 10:
    #     raise ValueError("Cannot fit the ship in the board!")

    # board_positions = []

    # for i in range(ship_size):
    #     board_positions.append(f"{letters_dict[(col_start_pos + i) % 10] }{row_start_pos}")
    
    # board_positions = get_horizontal_positions(start_pos, ship_num)
    # ship = Ship()
    # print("board_positions:", board_positions)
    pass
else:
    raise ValueError("Orientation invalid!")

import sys
sys.exit()

def tmp_fnc(start_pos, ship_num, ship_orient):
    pass

# F7 - 2_4 - V
# Adding boat to the column [F7 - F8 - F9 - F10 (F0)]
all_pos_dict["F7"] = yellow_text(" 2")
all_pos_dict["F8"] = yellow_text(" 2")
all_pos_dict["F9"] = yellow_text(" 2")
all_pos_dict["F0"] = yellow_text(" 2")

# C5 - 3_3 - V
# Adding boat to the column [C5 - C6 - C7]
all_pos_dict["C5"] = purple_text(" 3")
all_pos_dict["C6"] = purple_text(" 3")
all_pos_dict["C7"] = purple_text(" 3")

# H7 - 4_3 - H
# Adding boat to the column [H7 - I7 - J7]
all_pos_dict["H7"] = cyan_text(" 4")
all_pos_dict["I7"] = cyan_text(" 4")
all_pos_dict["J7"] = cyan_text(" 4")

# I3 - 5_2 - V
# Adding boat to the column [I3 - I4]
all_pos_dict["I3"] = lightgrey_text(" 5")
all_pos_dict["I4"] = lightgrey_text(" 5")

for pos, value in all_pos_dict.items():
    battleship_map = battleship_map.replace(pos, value)


print(battleship_map)