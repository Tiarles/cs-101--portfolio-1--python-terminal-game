
## Introduction

As part of my portfolio project, I present the Battleship game with console output. The game version is accordingly with the first version of the Battleship game ([The 1990 Milton Bradley version](https://www.hasbro.com/common/instruct/battleship.pdf)).

The game was chosen because of my passion for Battleship and was developed using Object-Oriented Programming, and basic structures in Python.

I pushed the project to my GitHub page ([cs-101--portfolio-1--python-terminal-game](https://github.com/Tiarles/cs-101--portfolio-1--python-terminal-game)). The file contents in the repository is the following:
- Module ``main.py``, used to start the game.
- Module ``classes.py`` contains three classes used for the game: ``Game``, ``Board``, and ``Ship``. 
- Module ``functions.py`` has two functions used through the methods. 
- Module ``constant.py`` imports the content from the ``screen_texts/`` folder files to be used by the classes methods.

<!-- , which includes text files for game images and Python files for the main program, classes, functions, and constants. -->

<!-- The folder  contains all the messages shown in the game. These messages are read as files in the ``constants.py`` module, which is imported by the other modules to incorporate the messages in the game. -->

Also, the game  counts with a *Help Documentation*. It is a game quickstart and shows the symbols used for the board representation:

![Help Documentation](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/xxc08drjzz5wew6fm9hc.png)
<small>**Figure 1**: The Help documentation.</small>

## Code walkthrough

The ``main.py`` creates a game instace of ``Game``, which also instaces two empty boards. The actors of the game are the ``Player`` and the ``Computer``, each one is represented by ``Board`` instance.

Still in the main program is called the method ``Game.run()``, this method calls two other methods of the ``Game`` class that split the game in two phases: the setting board (``Game.start_game()``) phase, and the battle phase (``Game.start_battle()``).

The ``Game.start_game()``:
1. Prints the welcome screen show on **Figure 1**. This offers options to [1] Start game, get [2] Help, or [3] Exit, and
2. Set the ``Player`` board.

![Main game screen](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/t8gz43qx0x2qk7sej4aa.png)

<small>**Figure 2**: Landing screen of the game (constant ``SCREEN_INTRO``).</small>

### Phase: Start game

When Start Game is selected, the user is asked if they wish to place the ships on their board or add them randomly. For the ``Computer``, the board is always set randomly. When the user selects manual selection, the following screen is shown:

![Set your board START](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/k5dqak0k77bfbls168y5.png)
<small>**Figure 3**: Set board manually for ``Player`` (``print(player_board)``).</small>

Always the user input is checked. When manually ship placement ships is selected the user is first ask for which ship will be placed first (numbers from 1 to 5) and only the remaining boats are allowed to be tiped in every round of placement.

After selecting the boat, the user is asked to type the start position of the boat, which should start with a letter from "A" to "J" follow by a number, from 1 to 10. The last input for each ship is the boat orientation on the board.

When all the data is checked, is created an instance of the class ``Ship``, and the method ``Board.add_ship_on_the_board(ship)`` tries to place ship in the ``Player`` board, if the boat cannot occupied the space, due to an overflow of the board limits, the user is asked to reinsert the data again.

When random selection is chosen, a method ``Board.set_random_positions()`` choses randomly the same data that is requested for the user, with the same structure to check and validate the position previously presented.

This is how the board looks after the first insertion:

![Set your board EXAMPLE](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/vmtc78jnfawf5k0peguw.png)
<small>**Figure 4**: First round of board insertion (Ship *Carrier, 1*, start postion *b7*, orientation *h*).</small>

Considering that the ship's placement is the following: 

- Ship ``1`` (*Carrier*), Start position: ``B7``, Orientation: ``H``
- Ship ``2`` (*Battleship*), Start position: ``I3``, Orientation: ``V``
- Ship ``3`` (*Destroyer*), Start position: ``C2``, Orientation: ``V``
- Ship ``4`` (*Submarine*), Start position: ``E5``, Orientation: ``H``
- Ship ``5`` (*Patrol Boat*), Start position: ``H8``, Orientation: ``V``

The Final ``Player`` board looks like this:

![Final board setup](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/mk6ksdt6epczgnuiznzp.png)
<small>**Figure 5**: Final board setup.</small>

After the user presses Enter on the previous screen, the battle starts.

### Phase: Start battle

The image below shows the *Round 1* of the game. The board on the left is player one, with all the initial positions visible. In the middle is the computer board, with the position hidden and represented by a dot (`` .``). And on the left is the score, which shows how many ship spots were hit for each player. The first player to have all the positions hit loses the game.

![Battleship starts](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/et7zw1fajixfvi1n3iyd.png)
<small>**Figure 6**: Battle starts, waiting for the ``Player`` input (``print(game)``).</small>


<!-- The ``classes.py`` module contains three classes: ``Game``, ``Board``, and ``Ship``. The ``Game`` class creates two instances of ``Board``, which create five instances of ``Ship``, one for each placed on the board, accordingly with the first version of the Battleship game ([The 1990 Milton Bradley version](https://www.hasbro.com/common/instruct/battleship.pdf)). -->

<!-- The ``functions.py`` module has only two functions used through the methods. One is called ``join_messages``, which is useful for appending two multiline strings side by side, like the boards and the Ship info, to help guide the user on how to place them on the board. -->

<!-- One is called ``join_messages``, which is useful for appending two multiline strings side by side, like the boards and the Ship info, to help guide the user on how to place them on the board. -->



<!-- The folder ``screen_texts`` contains all the messages shown in the game. These messages are read as files in the ``constants.py`` module, which is imported by the other modules to incorporate the messages in the game. -->

If the user (or the random algorithm for the PC), enters a invalid or hitten position on the board the game request to the user to re-enter the value. During the rounds, the function ``game.have_winner()`` return constantly ``False`` until a winner can be declared.  After rounds and rounds of positions being hit, the following screen is shown when all the positions of a specific player are depleted: in this example, ``Player`` won.

![end game](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/f9dlwx44zhatulzinbpu.png)
<small>**Figure 7**: Battle had reach and end. Is game over (``SCREEN_DIV_THE_WINNER + SCREEN_DIV_PLAYER``).</small>

## Conclusion

This project was a fresh start after not publishing code for a while, I enjoed the learning benefitials that brougth me. I hope you enjoyed.