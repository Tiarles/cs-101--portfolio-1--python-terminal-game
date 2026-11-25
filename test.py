from classes import Ship


def get_text_w_color(text, color):
    if color == "red":
        return f"\033[31m{text}\033[0m"
    elif color == "green":
        return f"\033[92m{text}\033[0m"
    elif color == "yellow":
        return f"\033[93m{text}\033[0m"
    elif color == "purple":
        return f"\033[95m{text}\033[0m"
    elif color == "cyan":
        return f"\033[96m{text}\033[0m"
    elif color == "lightgrey":
        return f"\033[97m{text}\033[0m"
    else:
        raise AttributeError(f"Color {color} not available!")


class Board2:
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
        ╚═════════════════════════════╝
    """

    def __init__(self):
        self.map_positions = {pos: "  " for pos in self.positions}

    def add_ship_on_the_board(self, ship):
        color_by_id = {
            1: "green",
            2: "yellow",
            3: "purple",
            4: "cyan",
            5: "lightgrey"
        }

        for position in ship.get_all_position():
            self.map_positions[position] = get_text_w_color(f" {ship.id}", color_by_id[ship.id])


board = Board2()

all_pos_dict = board.map_positions

ship1 = Ship("1", "A2", "H")
print("ship1:", ship1.get_all_position())
board.add_ship_on_the_board(ship1)

#=============================================

ship2 = Ship("2", "F7", "V")
print("ship2.id", ship2.id, type(ship2.id))
print("ship2:", ship2.get_all_position())
board.add_ship_on_the_board(ship2)

#=============================================

ship3 = Ship("3", "C5", "V")
print("ship3.name", ship3.name)
print("ship3:", ship3.get_all_position())
board.add_ship_on_the_board(ship3)

#=============================================

ship4 = Ship("4", "H7", "H")
print("ship4.name", ship4.name)
print("ship4:", ship4.get_all_position())
board.add_ship_on_the_board(ship4)

#=============================================

ship5 = Ship("5", "I3", "V")
print("ship5.name", ship5.name)
print("ship5:", ship5.get_all_position())
board.add_ship_on_the_board(ship5)

#=============================================

# print(board.map_positions)
battleship_map = board.battleship_map_template
for pos, value in all_pos_dict.items():
    battleship_map = battleship_map.replace(pos, value)


print(battleship_map)
