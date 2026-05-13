import sys


def rush(x, y):
    """
    Display the Assignment 2 rectangle pattern.

    Args:
        x (int): Width of the rectangle.
        y (int): Height of the rectangle.
    """
    width = x
    height = y

    if not _dimensions_are_valid(width, height):
        print("Invalid size", file=sys.stderr)
        return

    for row_number in range(height):
        line_characters = []
        for column_number in range(width):
            line_characters.append(
                _character_for_position(row_number, column_number, width, height)
            )
        print("".join(line_characters))


def _dimensions_are_valid(width, height):
    return isinstance(width, int) and isinstance(height, int) and width > 0 and height > 0


def _character_for_position(row_number, column_number, width, height):
    if width == 1 or height == 1:
        return "*"

    is_top_row = row_number == 0
    is_bottom_row = row_number == height - 1
    is_left_column = column_number == 0
    is_right_column = column_number == width - 1

    if is_top_row and is_left_column:
        return "/"
    if is_top_row and is_right_column:
        return "\\"
    if is_bottom_row and is_left_column:
        return "\\"
    if is_bottom_row and is_right_column:
        return "/"
    if is_top_row or is_bottom_row or is_left_column or is_right_column:
        return "*"
    return " "
