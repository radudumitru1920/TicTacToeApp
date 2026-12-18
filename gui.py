import pygame
import time
from board import Board
from rules import check_draw, check_winner, make_move

WIDTH, HEIGHT = 600, 600
CELL_SIZE = WIDTH // 3
LINE_WIDTH = 10

BG_COLOR = (255, 0, 205)
LINE_COLOR = (0, 0 ,0)
X_COLOR = (0, 0, 0)
O_COLOR = (0, 0, 0)

def draw_grid(screen):
    pygame.draw.line(screen, LINE_COLOR, (CELL_SIZE, 0), (CELL_SIZE, 3 * CELL_SIZE), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (2 * CELL_SIZE, 0), (2 * CELL_SIZE, 3 * CELL_SIZE), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, CELL_SIZE), (3 * CELL_SIZE, CELL_SIZE), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, 2 * CELL_SIZE), (3* CELL_SIZE, 2 * CELL_SIZE), LINE_WIDTH)

def draw_marks(screen, board: Board):
    for row in range(3):
        for col in range(3):
            center_x = col * CELL_SIZE + CELL_SIZE // 2
            center_y = row * CELL_SIZE + CELL_SIZE // 2

            if board.grid[row][col] == 'o':
                pygame.draw.circle(screen, O_COLOR, (center_x, center_y), 60, 12)
            if board.grid[row][col] == 'x':
                pygame.draw.line(screen, X_COLOR, (center_x - 55, center_y - 55), (center_x + 55, center_y + 55), LINE_WIDTH)
                pygame.draw.line(screen, X_COLOR, (center_x + 55, center_y - 55), (center_x - 55, center_y + 55), LINE_WIDTH)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH,HEIGHT))
    clock = pygame.time.Clock()

    board = Board()
    game_over = False

    current_player = 'x'
    running  = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                mouse_x, mouse_y = event.pos
                col = mouse_x // CELL_SIZE
                row = mouse_y // CELL_SIZE

                make_move(board, row, col, current_player)
                
                winner = check_winner(board)
                if winner:           
                    game_over = True

                is_draw = check_draw(board)
                if is_draw == True and winner == None:
                    board.display_console()
                    print('Draw')
                    game_over = True
                
                if make_move(board, row, col ,current_player):
                    if current_player == 'x':
                        current_player = 'o'
                    elif current_player == 'o':
                        current_player = 'x'

            if game_over == True and event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                board.reset_board()
                game_over = False
                current_player = 'x'

        screen.fill(BG_COLOR)                
        draw_grid(screen)
        draw_marks(screen, board)
        pygame.display.flip()                    

    clock.tick(30)

if __name__ == '__main__':
    main()