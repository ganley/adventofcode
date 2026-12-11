import sys

# # is an obstruction; no traces can pass through this tile.
# . is a damaged trace. A trace clearly was supposed to be here, but you
#   can't tell what shape it needs to be.
# | is a vertical trace. It connects to the tiles above and below it.
# - is a horizontal trace. It connects to its left and right.
# The last four types of tiles are all corner-shaped traces:
#   F connects to the tile below it and the tile to the right.
#   7 connects to the tile below it and the tile to the left.
#   L connects to the tile above it and the tile to the right.
#   J connects to the tile above it and the tile to the left.


def read_board():
    board = []
    for row in sys.stdin:
        board.append(row.strip())
    return board


def print_board(board):
    for row in board:
        print(row)


def assign_s_i(s, i, c):
    return s[:i] + c + s[i + 1:]


def deduce(board):
    progress = False
    height = len(board)
    width = len(board[0])
    for i, row in enumerate(board):
        assert len(row) == width
        for j, c in enumerate(row):
            if c == '.':
                up = '#' if i == 0 else board[i - 1][j]
                down = '#' if i == height - 1 else board[i + 1][j]
                left = '#' if j == 0 else board[i][j - 1]
                right = '#' if j == width - 1 else board[i][j + 1]

                must_up = up in "|F7"
                cant_up = up in "#-LJ"
                must_down = down in "|LJ"
                cant_down = down in "#-7F"
                must_left = left in "-FL"
                cant_left = left in "#|J7"
                must_right = right in "-7J"
                cant_right = right in "#|FL"

                #print(f"{i=} {j=} {up=} {down=} {left=} {right=} {must_up=} {must_down=} {must_left=} {must_right=} {cant_up=} {cant_down=} {cant_left=} {cant_right=}") 

                new_c = None
                if must_up:
                    if must_down or (cant_left and cant_right):
                        new_c = '|'
                    elif must_left or (cant_down and cant_right):
                        new_c = 'J'
                    elif must_right or (cant_down and cant_left):
                        new_c = 'L'
                elif must_down:
                    if must_up or (cant_left and cant_right):
                        new_c = '|'
                    elif must_left or (cant_up and cant_right):
                        new_c = '7'
                    elif must_right or (cant_up and cant_left):
                        new_c = 'F'
                elif must_left:
                    if must_up or (cant_down and cant_right):
                        new_c = 'J'
                    elif must_down or (cant_up and cant_right):
                        new_c = '7'
                    elif must_right or (cant_up and cant_down):
                        new_c = '-'
                elif must_right:
                    if must_up or (cant_down and cant_left):
                        new_c = 'L'
                    elif must_down or (cant_up and cant_left):
                        new_c = 'F'
                    elif must_left or (cant_up and cant_down):
                        new_c = '-'
                elif cant_up and cant_down:
                    new_c = '-'
                elif cant_up and cant_left:
                    new_c = 'F'
                elif cant_up and cant_right:
                    new_c = '7'
                elif cant_down and cant_left:
                    new_c = 'L'
                elif cant_down and cant_right:
                    new_c = 'J'
                elif cant_left and cant_right:
                    new_c = '|'

                if new_c is not None:
                    #print(f"[{i}][{j}] <- {new_c}")
                    board[i] = assign_s_i(board[i], j, new_c)
                    return True
                    
    return False
        


# | takes 2 microseconds to print.
# - takes 3 microseconds to print.
# F takes 5 microseconds to print.
# 7 takes 7 microseconds to print.
# L takes 11 microseconds to print.
# J takes 13 microseconds to print.
# However, these are only the base print times; to find the actual
# print time of a tile, you need to multiply the base print time by the
# tile's position factor. The position factor starts at 1; it goes up by
# 1 for each tile between this tile and the top edge of the board, and it
# goes up by 1000 for each tile between this tile and the left edge of
# the board.

costs = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '#': 0,
    '.': 0
}

def score(board):
    width = len(board[0])
    score = 0
    for i, row in enumerate(board):
        assert len(row) == width
        for j, c in enumerate(row):
            pf = 1 + i + (j * 1000)
            score += costs[c] * pf
    return score

board = read_board()
while deduce(board):
    pass
print_board(board)
print(score(board))

