######################################################
### Random board generation to be used by the player
###     and the PC.
#

from classes import Board, Ship
import random

random_board = Board()

# TODO: Name of the method
# random_board.set_randomly()
boat = 1
while boat < 5+1:
    rand_letter = random.choice(["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"])
    rand_number = random.choice([f"{num}" for num in range(1, 11)])
    rand_start_pos = f"{rand_letter}{rand_number}"
    rand_orientation = random.choice(["H", "V"])

    ship = Ship(f"{boat}", rand_start_pos, rand_orientation)
    # print(ship)

    success = random_board.add_ship_on_the_board(ship)
    if success:
        boat += 1

print(random_board)




######################################################
### Tests for creating the join_messages function
#
# message_a = """
#     Current board map:                 
#          A  B  C  D  E  F  G  H  I  J  
#         ╔═════════════════════════════╗
#       1 ║  |  |  |  |  |  |  |  |  |  ║
#       2 ║  |  |  |  |  |  |  |  |  |  ║
#       3 ║  |  |  |  |  |  |  |  |  |  ║
#       4 ║  |  |  |  |  |  |  |  |  |  ║
#       5 ║  |  |  |  |  |  |  |  |  |  ║
#       6 ║  |  |  |  |  |  |  |  |  |  ║
#       7 ║  |  |  |  |  |  |  |  |  |  ║
#       8 ║  |  |  |  |  |  |  |  |  |  ║
#       9 ║  |  |  |  |  |  |  |  |  |  ║
#      10 ║  |  |  |  |  |  |  |  |  |  ║
#         ╚═════════════════════════════╝
# """

# message_b = """
# Ships list:
# No | Name        | Size
# 1  | Carrier     | 5
# 2  | Battleship  | 4
# 3  | Destroyer   | 3
# 4  | Submarine   | 3
# 5  | Patrol Boat | 2
# """

# final_message = """
#     Current board map                    ║  Ships list:
#          A  B  C  D  E  F  G  H  I  J    ║  No | Name        | Size
#         ╔═════════════════════════════╗  ║  1  | Carrier     | 5
#       1 ║ 1| 1| 1| 1| 1|  |  |  |  |  ║  ║  2  | Battleship  | 4
#       2 ║  |  |  |  |  |  |  |  |  |  ║  ║  3  | Destroyer   | 3
#       3 ║  |  |  |  |  |  |  |  |  |  ║  ║  4  | Submarine   | 3
#       4 ║  |  |  |  |  |  |  |  |  |  ║  ║  5  | Patrol Boat | 2
#       5 ║  |  |  |  |  |  |  |  |  |  ║  ║ 
#       6 ║  |  |  |  |  |  |  |  |  |  ║  ║ 
#       7 ║  |  |  |  |  |  |  |  |  |  ║  ║ 
#       8 ║  |  |  |  |  |  |  |  |  |  ║  ║ 
#       9 ║  |  |  |  |  |  |  |  |  |  ║  ║ 
#      10 ║  |  |  |  |  |  |  |  |  |  ║  ║ 
#         ╚═════════════════════════════╝  ║ 
# """

# print(final_message)



# final_message2 = """
#     Current board map                    ║  Computer board map                    
#          A  B  C  D  E  F  G  H  I  J    ║       A  B  C  D  E  F  G  H  I  J    
#         ╔═════════════════════════════╗  ║      ╔═════════════════════════════╗  
#       1 ║ 1| 1| 1| 1| 1|  |  |  |  |  ║  ║    1 ║ 1| 1| 1| 1| 1|  |  |  |  |  ║  
#       2 ║  |  |  |  |  |  |  |  |  |  ║  ║    2 ║  |  |  |  |  |  |  |  |  |  ║  
#       3 ║  |  |  |  |  |  |  |  |  |  ║  ║    3 ║  |  |  |  |  |  |  |  |  |  ║  
#       4 ║  |  |  |  |  |  |  |  |  |  ║  ║    4 ║  |  |  |  |  |  |  |  |  |  ║  
#       5 ║  |  |  |  |  |  |  |  |  |  ║  ║    5 ║  |  |  |  |  |  |  |  |  |  ║  
#       6 ║  |  |  |  |  |  |  |  |  |  ║  ║    6 ║  |  |  |  |  |  |  |  |  |  ║  
#       7 ║  |  |  |  |  |  |  |  |  |  ║  ║    7 ║  |  |  |  |  |  |  |  |  |  ║  
#       8 ║  |  |  |  |  |  |  |  |  |  ║  ║    8 ║  |  |  |  |  |  |  |  |  |  ║  
#       9 ║  |  |  |  |  |  |  |  |  |  ║  ║    9 ║  |  |  |  |  |  |  |  |  |  ║  
#      10 ║  |  |  |  |  |  |  |  |  |  ║  ║   10 ║  |  |  |  |  |  |  |  |  |  ║  
#         ╚═════════════════════════════╝  ║      ╚═════════════════════════════╝  
# """
# print(final_message2)


# def print_join_messages(message_a, message_b, divider="║"):
#     message_a_strip = message_a.strip("\n")
#     message_b_strip = message_b.strip("\n")
    
#     message_a_split = message_a_strip.split("\n")
#     message_b_split = message_b_strip.split("\n")

#     size_a = len(message_a_split)
#     size_b = len(message_b_split)

#     size = max(size_a, size_b)
    
#     for n_line in range(size):
#         if n_line < size_a:
#             line_a = message_a_split[n_line]
#         else:
#             line_a = ""
        
#         if n_line < size_b:
#             line_b = message_b_split[n_line]
#         else:
#             line_b = ""

#         print(f"{line_a}  {divider}  {line_b}")
    


# print_join_messages(message_a, message_b)

######################################################
### Tests for creating the Ship class
#
# from classes import Ship, Board

# board = Board()

# all_pos_dict = board.map_positions

# ship1 = Ship("1", "A2", "H")
# print("ship1:", ship1.get_all_position())
# board.add_ship_on_the_board(ship1)

# #=============================================

# ship2 = Ship("2", "F7", "V")
# print("ship2.id", ship2.id, type(ship2.id))
# print("ship2:", ship2.get_all_position())
# board.add_ship_on_the_board(ship2)

# #=============================================

# ship3 = Ship("3", "C5", "V")
# print("ship3.name", ship3.name)
# print("ship3:", ship3.get_all_position())
# board.add_ship_on_the_board(ship3)

# #=============================================

# ship4 = Ship("4", "H7", "H")
# print("ship4.name", ship4.name)
# print("ship4:", ship4.get_all_position())
# board.add_ship_on_the_board(ship4)

# #=============================================

# ship5 = Ship("5", "I3", "V")
# print("ship5.name", ship5.name)
# print("ship5:", ship5.get_all_position())
# board.add_ship_on_the_board(ship5)

# #=============================================

# # print(board.map_positions)
# battleship_map = board.battleship_map_template
# for pos, value in all_pos_dict.items():
#     battleship_map = battleship_map.replace(pos, value)


# print(battleship_map)
