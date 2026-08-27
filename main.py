import random
import sys

WIDTH = 300
HEIGHT = 600

BLOCK = 30
COLS = 10
ROWS = 20

NORMAL_DROP = 0.5
FAST_DROP = 0.05

board = [
    [0 for _ in range(COLS)]
    for _ in range(ROWS)
]

SHAPES = [
    [[1, 1, 1, 1]],

    [[1, 1],
     [1, 1]],

    [[0, 1, 0],
     [1, 1, 1]],

    [[1, 0, 0],
     [1, 1, 1]],

    [[0, 0, 1],
     [1, 1, 1]],

    [[0, 1, 1],
     [1, 1, 0]],

    [[1, 1, 0],
     [0, 1, 1]]
]

COLORS = [
    "cyan",
    "yellow",
    "purple",
    "orange",
    "blue",
    "green",
    "red"
]

piece = None
piece_x = 0
piece_y = 0
piece_color = 0

score = 0
game_over = False

drop_timer = 0


# =========================
# NEW PIECE
# =========================

def new_piece():

    global piece
    global piece_x
    global piece_y
    global piece_color

    piece = random.choice(SHAPES)
    piece_color = random.randrange(len(COLORS))

    piece_x = COLS // 2 - len(piece[0]) // 2
    piece_y = 0


# =========================
# DRAW
# =========================

def draw():

    screen.fill("black")

    # Board
    for y in range(ROWS):

        for x in range(COLS):

            if board[y][x]:

                draw_block(
                    x,
                    y,
                    COLORS[board[y][x] - 1]
                )

            else:

                screen.draw.rect(
                    Rect(
                        x * BLOCK,
                        y * BLOCK,
                        BLOCK,
                        BLOCK
                    ),
                    "gray"
                )

    # Current piece
    if piece and not game_over:

        for y, row in enumerate(piece):

            for x, value in enumerate(row):

                if value:

                    draw_block(
                        piece_x + x,
                        piece_y + y,
                        COLORS[piece_color]
                    )

    # Score
    screen.draw.text(
        f"Score: {score}",
        topleft=(5, 5),
        fontsize=20,
        color="white"
    )

    screen.draw.text(
            f"PRESS 'Q' TO EXIT",
            topright=(295, 5),
            fontsize=20,
            color="red"
        )

    # Game over
    if game_over:

        screen.draw.filled_rect(
            Rect(25, 230, 250, 120),
            "white"
        )

        screen.draw.text(
            "GAME OVER",
            center=(WIDTH / 2, 270),
            fontsize=35,
            color="red"
        )

        screen.draw.text(
            f"Score: {score}",
            center=(WIDTH / 2, 310),
            fontsize=25,
            color="black"
        )

        screen.draw.text(
            "Press R to restart and Q to exit",
            center=(WIDTH / 2, 335),
            fontsize=18,
            color="black"
        )


# =========================
# DRAW BLOCK
# =========================

def draw_block(x, y, color):

    rect = Rect(
        x * BLOCK,
        y * BLOCK,
        BLOCK,
        BLOCK
    )

    screen.draw.filled_rect(
        rect,
        color
    )

    screen.draw.rect(
        rect,
        "black"
    )


# =========================
# COLLISION
# =========================

def can_move(dx, dy):

    for y, row in enumerate(piece):

        for x, value in enumerate(row):

            if not value:
                continue

            new_x = piece_x + x + dx
            new_y = piece_y + y + dy

            # Left / Right
            if new_x < 0 or new_x >= COLS:
                return False

            # Bottom
            if new_y >= ROWS:
                return False

            # Existing block
            if new_y >= 0 and board[new_y][new_x]:
                return False

    return True


# =========================
# MOVE DOWN
# =========================

def move_down():

    global piece_y

    if can_move(0, 1):

        piece_y += 1

    else:

        lock_piece()


# =========================
# LOCK PIECE
# =========================

def lock_piece():

    global game_over

    for y, row in enumerate(piece):

        for x, value in enumerate(row):

            if value:

                board_y = piece_y + y
                board_x = piece_x + x

                if board_y < 0:

                    game_over = True
                    return

                board[board_y][board_x] = piece_color + 1

    clear_lines()

    new_piece()

    if not can_move(0, 0):

        game_over = True


# =========================
# CLEAR LINES
# =========================

def clear_lines():

    global board
    global score

    new_board = []

    for row in board:

        if all(row):

            score += 100

        else:

            new_board.append(row)

    while len(new_board) < ROWS:

        new_board.insert(
            0,
            [0 for _ in range(COLS)]
        )

    board = new_board


# =========================
# ROTATE
# =========================

def rotate_piece():

    global piece

    rotated = [
        list(row)
        for row in zip(*piece[::-1])
    ]

    old_piece = piece

    piece = rotated

    if not can_move(0, 0):

        piece = old_piece


# =========================
# UPDATE
# =========================

def update(dt):

    global drop_timer

    if game_over:
        return

    drop_timer += dt

    # Hold DOWN = fast drop
    if keyboard.down:

        if drop_timer >= FAST_DROP:

            move_down()
            drop_timer = 0

    # Normal automatic drop
    else:

        if drop_timer >= NORMAL_DROP:

            move_down()
            drop_timer = 0


# =========================
# RESTART
# =========================

def restart_game():

    global board
    global score
    global game_over
    global drop_timer

    board = [
        [0 for _ in range(COLS)]
        for _ in range(ROWS)
    ]

    score = 0
    game_over = False
    drop_timer = 0

    new_piece()


# =========================
# KEYBOARD
# =========================

def on_key_down(key):

    global piece_x
     # QUIT
    if key == keys.Q:
    
        sys.exit()

    if game_over:

        if key == keys.R:
            restart_game()

        return

    # LEFT
    if key == keys.LEFT:

        if can_move(-1, 0):
            piece_x -= 1

    # RIGHT
    elif key == keys.RIGHT:

        if can_move(1, 0):
            piece_x += 1

    # ROTATE
    elif key == keys.UP:

        rotate_piece()

    # RESTART
    elif key == keys.R:

        restart_game()




# =========================
# START GAME
# =========================

new_piece()