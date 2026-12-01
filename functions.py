"""Module two store two functions used through the classes module"""


def join_messages(message_a, message_b, divider="║"):
    """For the console output, puts side by side two strings united
    by line with a divider."""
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


def check_is_position(position):
    """Check if input entered by the user is valid."""
    if position == "":
        print(f"Warning: Column position '{position}' invalid, please try again!")
        return False

    if position[0].upper() not in ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]:
        print(f"Warning: Column position '{position[0]}' invalid, please try again!")
        return False

    if position[1:] not in [f"{i}" for i in range(11)]:
        print(f"Warning: Row position '{position[1:]}' invalid, please try again!")
        return False

    return True
