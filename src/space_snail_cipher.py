# https://www.codewars.com/kata/6a37e118ef0c62f1772b6c6d

CW_DIRS = [(1, 0), (0, -1), (-1, 0), (0, 1)]   # Down, Left, Up, Right
CCW_DIRS = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # Down, Right, Up, Left


ORIENTATIONS = {
    1: ((1, 0), "CW"),    # Down, Clockwise
    2: ((1, 0), "CCW"),   # Down, Counter-Clockwise
    3: ((0, 1), "CW"),    # Right, Clockwise
    4: ((0, 1), "CCW"),   # Right, Counter-Clockwise
    5: ((-1, 0), "CW"),   # Up, Clockwise
    6: ((-1, 0), "CCW"),  # Up, Counter-Clockwise
    7: ((0, -1), "CW"),   # Left, Clockwise
    8: ((0, -1), "CCW"),  # Left, Counter-Clockwise
}

def parse_key(key: int) -> tuple[bool, int, int]:
    """
    Parses key into:
      - is_center_out: True if positive, False if negative
      - orientation: Integer from 1 to 8
      - gap: Integer from 0 to 9
    """
    is_center_out = key > 0
    key_str = str(abs(key))
    
    orientation = int(key_str[0])  # First digit
    gap = int(key_str[1]) if len(key_str) > 1 else 0  # Second digit (defaults to 0 if missing)
    return is_center_out, orientation, gap


def get_orientation_rules(orientation: int) -> tuple[tuple[int, int], str]:
    """
    Translates orientation digit (1-8) into:
      - initial_direction: (dr, dc)
      - turn_direction: 'CW' (clockwise) or 'CCW' (counter-clockwise)
    """
    orient_and_direction_tuple = ORIENTATIONS.get(orientation)
    if not orient_and_direction_tuple:
        raise ValueError("Invalid orientation")
    return orient_and_direction_tuple


def generate_spiral_path(length: int, orientation: int, gap: int) -> list[tuple[int, int]]:
    """
    Traces the spiral path from center (0, 0) outward for `length` steps,
    accounting for gap width and orientation turning rules.
    Returns ordered list of (row, col) coordinates.
    """
    orientation_tuples = ORIENTATIONS.get(orientation)
    next_move = orientation_tuples[0]
    turn_direction = orientation_tuples[1]
    row, col = 0, 0
    seq = []
    seq.append((row, col))  # Start at center
    for idx in range(0, length-1):
        row += next_move[0]
        col += next_move[1]
        seq.append((row, col))

    return seq


def get_reading_order_permutation(path: list[tuple[int, int]], is_center_out: bool) -> list[int]:
    """
    Maps text character positions along the spiral to reading-order 
    grid positions (top-to-bottom, left-to-right).
    """
    pass


def encode(plaintext: str, key: int) -> str:
    """
    Encodes plaintext using the Spaced Snail Cipher key.
    """
    pass


def decode(cipher: str, key: int) -> str:
    """
    Decodes cipher text back to plaintext using the Spaced Snail Cipher key.
    """
    pass