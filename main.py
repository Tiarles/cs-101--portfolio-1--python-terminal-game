from classes import Ship, Board

# ships_dict = {
# #   No.   Class of ship  Size
#     "1": ("Carrier    ", 5),
#     "2": ("Battleship ", 4),
#     "3": ("Destroyer  ", 3),
#     "4": ("Submarine  ", 3),
#     "5": ("Patrol Boat", 2)
# }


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

    def start_game(self):
        print(self.intro)

        option = input("Select option: ")

        while option not in ["1", "2", "3"]:
            option = input(f"Option {option} is invalid! Select another option: ")

        self.main_page_option = option

    def get_start_game_option(self):
        if self.main_page_option == "1":
            # self.setup_board()
            pass
        elif self.main_page_option == "2":
            pass
        elif self.main_page_option == "3":
            print("Exiting the game. Come around another time!")
            import sys
            sys.exit()

    def setup_board(self):
        set_game_start(self)



game = Game()
board = Board()

game.start_game()
print("Selected option:", game.main_page_option)
game.get_start_game_option()


def set_game_start(board):
    # List of boats that are still available for placement
    boats = [1, 2, 3, 4, 5]
    board.reset_board()
    prev_message = ""

    while len(boats) > 0:
        print(board)
        print("=======================")
        print(prev_message)
        # board.show_map()
        # board.show_ships_list()

        # red_text = lambda text: f"\033[31m{text}\033[0m"
        # green_text = lambda text: f"\033[92m{text}\033[0m"
        # def prGreen(s): print("\033[92m {}\033[00m".format(s))
    
        # print(red_text("Red text"))
        # print(green_text("Green text"))

        ship_num = input(f"Place your ships. Select ship number {boats}: ")
        start_pos = input("Select starting point (eg. A2): ")
        orientation = input("Select orientation (H/V): ")

        ship = Ship(ship_num, start_pos, orientation)
        success = board.add_ship_on_the_board(ship)
        # print(ship)
        if success:
            boats.remove(ship.id)
            prev_message = f"{ship} added successfully!"
        else:
            prev_message = f"{ship} failed to be added! {ship.get_all_position()}"

set_game_start(board)


