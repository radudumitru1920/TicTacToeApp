class Board:

    def __init__ (self):
        self.grid: list[list[str]] = [[' ' for _ in range(3)]for _ in range(3)] 

    def on_board(self, row: int, col: int):
        if row | col > 2 | row | col < 0 :
            return False

        
    def empty_cell(self, row: int, col: int):
        if self.grid[row][col] == ' ':
            return True
        

    def mark_cell(self, row: int, col: int, mark: str):
        if mark != 'x' and mark != 'o':
            return -1
        
        if self.empty_cell(row, col):
            self.grid[row][col] = mark

    def is_full(self):
        for i in range(3):
            for j in range(3):
                if self.grid[i][j] == ' ':
                    return False
                else:
                    return True

    def display_console(self):
        for i in range(3):
            row = []
            for j in range(3):
                cell = self.grid[i][j]
                row.append(cell)
            print(' | '.join(row))
            print(5 * ('-' + ' '))






