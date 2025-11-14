import pygame
from collections import deque
import time

pygame.init()
WIDTH = 500
ROWS = 10
WIN = pygame.display.set_mode((WIDTH, WIDTH))
pygame.display.set_caption("Animated BFS Maze Solver")

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREY = (160, 160, 160)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (0, 0, 255)

maze = [
    ["S", 0, 1, 1, 1, 1, 1, 1, 1, 1],
    [1,  0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1,  0, 1, 0, 1, 0, 1, 1, 0, 1],
    [1,  0, 1, 0, 0, 0, 0, 1, 0, "E"],
    [1,  0, 1, 1, 1, 1, 0, 1, 1, 1],
    [1,  0, 0, 0, 0, 1, 0, 0, 0, 1],
    [1,  1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1,  0, 0, 0, 0, 0, 0, 1, 0, 1],
    [1,  0, 1, 1, 1, 1, 0, 1, 0, 1],
    [1,  0, 0, 0, 0, 0, 0, 1, 0, 1],
]

CELL = WIDTH // ROWS


def draw_grid():
    for x in range(0, WIDTH, CELL):
        pygame.draw.line(WIN, GREY, (x, 0), (x, WIDTH))
        pygame.draw.line(WIN, GREY, (0, x), (WIDTH, x))


def draw_maze():
    for r in range(ROWS):
        for c in range(ROWS):
            value = maze[r][c]
            color = WHITE

            if value == 1:
                color = BLACK
            elif value == "S":
                color = GREEN
            elif value == "E":
                color = RED

            pygame.draw.rect(WIN, color, (c * CELL, r * CELL, CELL, CELL))


def highlight_cell(r, c, color):
    pygame.draw.rect(WIN, color, (c * CELL, r * CELL, CELL, CELL))
    draw_grid()
    pygame.display.update()


def find_positions():
    start = end = None
    for r in range(ROWS):
        for c in range(ROWS):
            if maze[r][c] == "S":
                start = (r, c)
            elif maze[r][c] == "E":
                end = (r, c)
    return start, end


def animate_bfs(start, end):
    queue = deque([start])
    visited = set([start])
    parent = {}

    directions = [(0,1), (1,0), (0,-1), (-1,0)]

    while queue:
        r, c = queue.popleft()


        if (r, c) not in (start, end):
            highlight_cell(r, c, YELLOW)
            time.sleep(0.05)

        if (r, c) == end:
            break

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if (0 <= nr < ROWS and 0 <= nc < ROWS and
                maze[nr][nc] != 1 and (nr, nc) not in visited):

                visited.add((nr, nc))
                parent[(nr, nc)] = (r, c)
                queue.append((nr, nc))


    cur = end
    while cur != start:
        if maze[cur[0]][cur[1]] not in ("S", "E"):
            highlight_cell(cur[0], cur[1], BLUE)
        cur = parent[cur]
        time.sleep(0.05)


def main():
    run = True
    start, end = find_positions()

    while run:
        WIN.fill(WHITE)
        draw_maze()
        draw_grid()
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    animate_bfs(start, end)

    pygame.quit()


main()
