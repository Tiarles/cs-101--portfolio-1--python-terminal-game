from classes import Ship, Board

board = Board()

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
