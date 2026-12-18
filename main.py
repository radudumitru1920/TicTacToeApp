from board import Board
from rules import make_move, check_winner, check_draw

def main():
    board = Board()
    current_player = 'x'


    game = True
    while game == True:
        print()
        print('Current player:',current_player)
        board.display_console()

        try:
            row = int(input('Row (0-2) '))
            col = int(input('Collon (0-2) '))
        except ValueError:
            print('Index error')
            continue

        make_move(board, row, col, current_player)

        winner = check_winner(board)
        if winner:
            board.display_console()
            print('Winner:',winner)
            game = False

        is_draw = check_draw(board)
        if is_draw == True and winner == None:
            board.display_console()
            print('Draw')
            game = False

        if make_move(board, row, col ,current_player):
            if current_player == 'x':
                current_player = 'o'
            elif current_player == 'o':
                current_player = 'x'

if __name__ == '__main__':
    main()