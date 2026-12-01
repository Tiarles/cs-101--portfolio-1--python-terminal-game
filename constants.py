"""For game the screnn arts !
Styles from https://patorjk.com/software/taag/"""

# Digital
SCREEN_INTRO = """
    +-+-+-+-+-+-+-+-+-+-+
    |B|a|t|t|l|e|s|h|i|p|
    +-+-+-+-+-+-+-+-+-+-+
    The 1990 Milton Bradley version!

    [1] Start game
    [2] Help
    [3] Exit
"""

# Style: Future Smooth + Digital
SCREEN_SET_YOUR_BOARD = """
    +-+-+-+-+-+-+-+-+-+-++-+-+-+-+-+-+-+-+-+-+
    ╭─╮╭─╴╶┬╴   ╷ ╷╭─╮╷ ╷╭─╮   ╭╮ ╭─╮╭─╮╭─╮╶┬╮
    ╰─╮├╴  │    ╰┬╯│ ││ │├┬╯   ├┴╮│ │├─┤├┬╯ ││
    ╰─╯╰─╴ ╵     ╵ ╰─╯╰─╯╵╰╴   ╰─╯╰─╯╵ ╵╵╰╴╶┴╯
    +-+-+-+-+-+-+-+-+-+-++-+-+-+-+-+-+-+-+-+-+
"""

SCREEN_CHOSEN_RANDOM = """
    +-+-+-+-+-+-+-+-+-+-++-+-+-+-+-+-+-+-+-+-++-+-+-+-+-+-+-+
    ╭─╴╷ ╷╭─╮╭─╮╭─╴╭╮╷   ╭─╮╭─╮╭╮╷╶┬╮╭─╮╭┬╮   ╭╮ ╭─╮╭─╮╭─╮╶┬╮
    │  ├─┤│ │╰─╮├╴ │╰┤   ├┬╯├─┤│╰┤ │││ ││││   ├┴╮│ │├─┤├┬╯ ││
    ╰─╴╵ ╵╰─╯╰─╯╰─╴╵ ╵   ╵╰╴╵ ╵╵ ╵╶┴╯╰─╯╵ ╵   ╰─╯╰─╯╵ ╵╵╰╴╶┴╯
    +-+-+-+-+-+-+-+-+-+-++-+-+-+-+-+-+-+-+-+-++-+-+-+-+-+-+-+
"""

SCREEN_BATTLESHIP_START = """
    +-+-+-+-+-+-+-+-+-+-++-+-+-+-+-+-+-+-+-+-++-+-+-+-+-
    ╭╮ ╭─╮╶┬╴╶┬╴╷  ╭─╴╭─╮╷ ╷╷╭─╮   ╭─╮╶┬╴╭─╮╭─╮╶┬╴╭─╮╷╷╷
    ├┴╮├─┤ │  │ │  ├╴ ╰─╮├─┤│├─╯   ╰─╮ │ ├─┤├┬╯ │ ╰─╮╵╵╵
    ╰─╯╵ ╵ ╵  ╵ ╰─╴╰─╴╰─╯╵ ╵╵╵     ╰─╯ ╵ ╵ ╵╵╰╴ ╵ ╰─╯╵╵╵
    +-+-+-+-+-+-+-+-+-+-++-+-+-+-+-+-+-+-+-+-++-+-+-+-+-
"""

SCREEN_DIV_SHIPS_INFO = """
Ships list:
No | Name        | Size
1  | Carrier     | 5
2  | Battleship  | 4
3  | Destroyer   | 3
4  | Submarine   | 3
5  | Patrol Boat | 2
"""

SCREEN_DIV_SCORE_FORMAT = """
Destroyed fleet:
__________________________________
Ship           | Player | Computer
1 - Carrier    |  {p1}/5   | {c1}/5
2 - Battleship |  {p2}/4   | {c2}/4
3 - Destroyer  |  {p3}/3   | {c3}/3
4 - Submarine  |  {p4}/3   | {c4}/3
5 - Patrol     |  {p5}/2   | {c5}/2
"""

SCREEN_BOARD_FORMAT = """
    A  B  C  D  E  F  G  H  I  J  
   ╔═════════════════════════════╗
 1 ║A1┋B1┋C1┋D1┋E1┋F1┋G1┋H1┋I1┋J1║
 2 ║A2┋B2┋C2┋D2┋E2┋F2┋G2┋H2┋I2┋J2║
 3 ║A3┋B3┋C3┋D3┋E3┋F3┋G3┋H3┋I3┋J3║
 4 ║A4┋B4┋C4┋D4┋E4┋F4┋G4┋H4┋I4┋J4║
 5 ║A5┋B5┋C5┋D5┋E5┋F5┋G5┋H5┋I5┋J5║
 6 ║A6┋B6┋C6┋D6┋E6┋F6┋G6┋H6┋I6┋J6║
 7 ║A7┋B7┋C7┋D7┋E7┋F7┋G7┋H7┋I7┋J7║
 8 ║A8┋B8┋C8┋D8┋E8┋F8┋G8┋H8┋I8┋J8║
 9 ║A9┋B9┋C9┋D9┋E9┋F9┋G9┋H9┋I9┋J9║
10 ║A0┋B0┋C0┋D0┋E0┋F0┋G0┋H0┋I0┋J0║
   ╚═════════════════════════════╝
"""


SCREEN_PLAYER_DIVISION = """
╟━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╢
"""

SCREEN_DIV_ROUND_FMT = """
    +-+-+-+-+-+-+-+
    |R|O|U|N|D| {round_num}
    +-+-+-+-+-+-+-+
"""

SCREEN_PLAYER_TURN = """
    +-+-+-+-+-+-+ +-+-+-+-+-+
    |P|L|A|Y|E|R| |T|U|R|N|!|
    +-+-+-+-+-+-+ +-+-+-+-+-+
"""

SCREEN_COMPUTER_TURN = """
    +-+-+-+-+-+-+-+-+ +-+-+-+-+-+
    |C|O|M|P|U|T|E|R| |T|U|R|N|!|
    +-+-+-+-+-+-+-+-+ +-+-+-+-+-+
"""

# Linguaholic Shadow 3D
SCREEN_DIV_THE_WINNER = """
██████████╗██╗                      ██╗     ██╗██╗                                       
╚═══██╔═══╝██████╗    ████╗         ██║     ██║╚═╝██████╗  ██████╗    ████╗  ██╗ ████╗██╗
    ██║    ██╔═══██╗████████╗       ██║ ██╗ ██║██╗██╔═══██╗██╔═══██╗████████╗████╔═══╝╚═╝
    ██║    ██║   ██║██╔═════╝       ████╔═████║██║██║   ██║██║   ██║██╔═════╝██╔═╝    ██╗
    ██║    ██║   ██║╚═██████╗       ██╔═╝ ╚═██║██║██║   ██║██║   ██║╚═██████╗██║      ╚═╝
    ╚═╝    ╚═╝   ╚═╝  ╚═════╝       ╚═╝     ╚═╝╚═╝╚═╝   ╚═╝╚═╝   ╚═╝  ╚═════╝╚═╝         
"""

# Linguaholic Shadow 3D
SCREEN_DIV_PLAYER = """
    ██████╗  ██╗                                      
    ██╔═══██╗██║  ██████╗  ██╗   ██╗  ████╗  ██╗ ████╗
    ██████╔═╝██║██╔═══██║  ██║   ██║████████╗████╔═══╝
    ██╔═══╝  ██║██║   ██║  ██║   ██║██╔═════╝██╔═╝    
    ██║      ██║╚═████████╗╚═██████║╚═██████╗██║      
    ╚═╝      ╚═╝  ╚═══════╝  ╚═══██║  ╚═════╝╚═╝      
                             ████╔═╝                  
                             ╚═══╝                    
"""

# Linguaholic Shadow 3D
SCREEN_DIV_COMPUTER = """
      ██████╗                                        ██╗                      
    ██╔═════╝  ████╗  ████████╗  ██████╗  ██╗   ██╗██████╗    ████╗  ██╗ ████╗
    ██║      ██╔═══██╗██╔═██╔═██╗██╔═══██╗██║   ██║╚═██╔═╝  ████████╗████╔═══╝
    ██║      ██║   ██║██║ ██║ ██║██║   ██║██║   ██║  ██║    ██╔═════╝██╔═╝    
    ╚═██████╗╚═████╔═╝██║ ██║ ██║██████╔═╝╚═██████║  ╚═████╗╚═██████╗██║      
      ╚═════╝  ╚═══╝  ╚═╝ ╚═╝ ╚═╝██╔═══╝    ╚═════╝    ╚═══╝  ╚═════╝╚═╝      
"""

SCREEN_HELP = """
    Help Documentation:
    ===================

    Intro
    -----
        This is a brief documentation about how to play the game and what the 
    symbols mean. At the beginning, the user can select to place the board 
    manually or randomly.
        If 'manual' is selected, the user needs to input the ship to be placed (1 to 5), the start
    position (eg. A7, I9, E10) and the orientation (H or V) of the ship. The
    initial board has the positions indications to easier the placement.
        After setting the board the game starts, it ends until one of the players
    destroy all the ships of the other one.
    
    Board symbols
    -------------
        The table below shows the different board symbols and their meaning:
        
        Symbol | Description
        -------+-----------------------------------------------------
            1  | Ship 'Carrier', shown only on the 'Player' board.
            2  | Ship 'Battleship', shown only on the 'Player' board.
            3  | Ship 'Destroyer', shown only on the 'Player' board.
            4  | Ship 'Submarine', shown only on the 'Player' board.
            5  | Ship 'Patrol Boat', shown only on the 'Player' board.
            .  | Position hidden on Computer board, available to the
               |     'Player' to choose.
            ~~ | Water.
            X  | Played position that hit the "water".
            +  | Played position that hit a Ship.
"""
