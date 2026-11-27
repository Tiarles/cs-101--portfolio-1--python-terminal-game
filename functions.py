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


def join_messages(message_a, message_b, divider="║"):
    message_a_strip = message_a.strip("\n")
    message_b_strip = message_b.strip("\n")
    
    message_a_split = message_a_strip.split("\n")
    message_b_split = message_b_strip.split("\n")

    size_a = len(message_a_split)
    size_b = len(message_b_split)

    size = max(size_a, size_b)
    
    new_message = ""
    
    for n_line in range(size):
        if n_line < size_a:
            line_a = message_a_split[n_line]
        else:
            line_a = ""
        
        if n_line < size_b:
            line_b = message_b_split[n_line]
        else:
            line_b = ""

        new_message += f"{line_a}  {divider}  {line_b}\n"

    return new_message


if __name__ == "__main__":
    message_a = """
    Current board map:                 
         A  B  C  D  E  F  G  H  I  J  
        ╔═════════════════════════════╗
      1 ║  |  |  |  |  |  |  |  |  |  ║
      2 ║  |  |  |  |  |  |  |  |  |  ║
      3 ║  |  |  |  |  |  |  |  |  |  ║
      4 ║  |  |  |  |  |  |  |  |  |  ║
      5 ║  |  |  |  |  |  |  |  |  |  ║
      6 ║  |  |  |  |  |  |  |  |  |  ║
      7 ║  |  |  |  |  |  |  |  |  |  ║
      8 ║  |  |  |  |  |  |  |  |  |  ║
      9 ║  |  |  |  |  |  |  |  |  |  ║
     10 ║  |  |  |  |  |  |  |  |  |  ║
        ╚═════════════════════════════╝
"""

    message_b = """
Ships list:
No | Name        | Size
1  | Carrier     | 5
2  | Battleship  | 4
3  | Destroyer   | 3
4  | Submarine   | 3
5  | Patrol Boat | 2
    """ 
    print(join_messages(message_a, message_b))
