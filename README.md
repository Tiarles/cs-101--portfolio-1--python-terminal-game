As part of my portfolio project, I present to you the Battleship game using the  console as output.

I pushed the project to my GitHub page ([cs-101--portfolio-1--python-terminal-game](https://github.com/Tiarles/cs-101--portfolio-1--python-terminal-game)), which includes text files for game images and Python files for the main program, classes, functions, and constants.

The main program imports the class Game, which contains the methods to set up the ``Player`` and ``Computer`` boards.

The ``classes.py`` module contains three classes: ``Game``, ``Board``, and ``Ship``. The ``Game`` class creates two instances of ``Board``, which create five instances of ``Ship``, one for each placed on the board, accordingly with the first version of the Battleship game ([The 1990 Milton Bradley version](https://www.hasbro.com/common/instruct/battleship.pdf)).

The ``functions.py`` module has only two functions used through the methods. One is called ``join_messages``, which is useful for appending two multiline strings side by side, like the boards and the Ship info, to help guide the user on how to place them on the board.

The folder ``screen_texts`` contains all the messages shown in the game. These messages are read as files in the ``constants.py`` module, which is imported by the other modules to incorporate the messages in the game.

The welcome screen has options to start the game, get help, or exit the game.

![Image description](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/t8gz43qx0x2qk7sej4aa.png)

The help menu is a game quickstart and shows the symbols used for the board representation:

![Image description](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/xxc08drjzz5wew6fm9hc.png)

The user is asked if they wish to place the ships on their board or add them randomly. For the ``Computer``, the board is always set randomly. When the user selects manual selection, the following screen is shown:

![Image description](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/k5dqak0k77bfbls168y5.png)

This is how the board looks after the first insertion:

![Image description](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/vmtc78jnfawf5k0peguw.png)

Considering that the ship's placement is the following: 

- Ship "1", Start position: B7, Orientation: H
- Ship "2", Start position: I3, Orientation: V
- Ship "3", Start position: C2, Orientation: V
- Ship "4", Start position: E5, Orientation: H
- Ship "5", Start position: H8, Orientation: V

The Final ``Player`` board looks like this:

![Image description](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/mk6ksdt6epczgnuiznzp.png)

After the user presses Enter on the previous screen, the battle starts. The image below shows round 1 of the game. The board on the left is player one, with all the initial positions visible. In the middle is the computer board, with the position hidden and represented by a dot (`` .``). And the left is the score, which shows how many ship spots were hit for each player. The first player to have all the positions hit loses the game.

![Image description](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/et7zw1fajixfvi1n3iyd.png)


