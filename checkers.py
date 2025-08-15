import pygame
import sys

# ---------------- Pygame Initialization ---------------- #
pygame.init()
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 8, 8
SQUARE_SIZE = WIDTH // COLS
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Checkers")

# Colors
LIGHT_GREY = (200, 200, 200)
BLACK = (30, 30, 30)
RED = (200, 50, 50)
BLUE = (50, 50, 200)
HIGHLIGHT = (50, 200, 50)

# ---------------- Board & Pieces ---------------- #
def create_board():
    board = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    for row in range(ROWS):
        for col in range(COLS):
            if (row + col) % 2 == 1:
                if row < 3:
                    board[row][col] = 'B'  # Blue
                elif row > 4:
                    board[row][col] = 'R'  # Red
    return board

board = create_board()
current_player = 'R'
selected_piece = None
valid_moves = []

# ---------------- Functions ---------------- #
def draw_board():
    for row in range(ROWS):
        for col in range(COLS):
            color = LIGHT_GREY if (row + col) % 2 == 0 else BLACK
            pygame.draw.rect(screen, color, (col*SQUARE_SIZE, row*SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def draw_pieces():
    for row in range(ROWS):
        for col in range(COLS):
            piece = board[row][col]
            if piece != 0:
                color = RED if piece == 'R' else BLUE
                pygame.draw.circle(screen, color, (col*SQUARE_SIZE + SQUARE_SIZE//2, row*SQUARE_SIZE + SQUARE_SIZE//2), SQUARE_SIZE//2 - 10)
    # Highlight valid moves
    for move in valid_moves:
        r, c = move
        pygame.draw.circle(screen, HIGHLIGHT, (c*SQUARE_SIZE + SQUARE_SIZE//2, r*SQUARE_SIZE + SQUARE_SIZE//2), 15)

def get_square_under_mouse(pos):
    x, y = pos
    row = y // SQUARE_SIZE
    col = x // SQUARE_SIZE
    return row, col

def get_valid_moves(row, col):
    moves = []
    piece = board[row][col]
    if piece == 0:
        return moves

    # Normal directions
    directions = [(-1, -1), (-1, 1)] if piece == 'R' else [(1, -1), (1, 1)]
    
    for dr, dc in directions:
        r, c = row + dr, col + dc
        # Simple move
        if 0 <= r < ROWS and 0 <= c < COLS and board[r][c] == 0:
            moves.append((r, c))
        # Capture move
        r2, c2 = row + 2*dr, col + 2*dc
        if 0 <= r2 < ROWS and 0 <= c2 < COLS and board[r2][c2] == 0:
            mid_piece = board[row + dr][col + dc]
            if mid_piece != 0 and mid_piece != piece:
                moves.append((r2, c2))
    return moves

def move_piece(start, end):
    global board
    sr, sc = start
    er, ec = end
    piece = board[sr][sc]
    board[er][ec] = piece
    board[sr][sc] = 0
    # Capture logic
    if abs(er - sr) == 2:
        captured_r = (sr + er) // 2
        captured_c = (sc + ec) // 2
        board[captured_r][captured_c] = 0

# ---------------- Main Loop ---------------- #
clock = pygame.time.Clock()
running = True

while running:
    draw_board()
    draw_pieces()
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            row, col = get_square_under_mouse(pygame.mouse.get_pos())
            if selected_piece:
                if (row, col) in valid_moves:
                    move_piece(selected_piece, (row, col))
                    current_player = 'B' if current_player == 'R' else 'R'
                selected_piece = None
                valid_moves = []
            else:
                if board[row][col] != 0 and board[row][col] == current_player:
                    selected_piece = (row, col)
                    valid_moves = get_valid_moves(row, col)

    clock.tick(60)

pygame.quit()
sys.exit()
