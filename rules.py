from board import Board

def make_move(board: Board, row: int, col: int, mark: str):
    if row > 2 or col > 2 or row < 0 or col < 0:
        return False
    if mark != 'x' and mark != 'o':
        return False
    if board.empty_cell(row, col) and board.on_board(row, col):
        board.mark_cell(row, col, mark)
    return True

def check_winner(board: Board):
    grid = board.grid
    winner = None
    for i in range(3):
        if (grid[i][0] == grid[i][1] == grid[i][2]) and grid[i][0] != ' ':
            winner = grid[i][0]
    for j in range(3):
        if (grid[0][j] == grid[1][j] == grid[2][j]) and grid[0][j] != ' ':
            winner = grid[0][j]
    if (grid[0][0] == grid[1][1] == grid[2][2]) and grid[0][0] != ' ':
        winner = grid[0][0]
    if (grid[0][2] == grid[1][1] == grid[2][0]) and grid[0][2] != ' ':
        winner = grid[0][2]
    return winner

def check_draw(board: Board):
    if board.is_full() is True:
        draw = True
        return draw


        

