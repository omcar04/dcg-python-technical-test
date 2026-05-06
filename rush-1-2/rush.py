import sys

def rush(x, y):
    """
    Display a square pattern based on x (width) and y (height)
    Args:
        x (int): Width of the square
        y (int): Height of the square
    """
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    # Handle single row or single column cases
    if x == 1 or y == 1:
        for row in range(y):
            print("*" * x)
        return

    for row in range(y):
        line = ""

        for col in range(x):
            # Check the current position in the grid
            is_top = row == 0
            is_bottom = row == y - 1
            is_left = col == 0
            is_right = col == x - 1

            # Choose the character based on position
            if is_top and is_left:
                line += "/"
            elif is_top and is_right:
                line += "\\"
            elif is_bottom and is_left:
                line += "\\"
            elif is_bottom and is_right:
                line += "/"
            elif is_top or is_bottom or is_left or is_right:
                line += "*"
            else:
                line += " "

        print(line)

