import pygame
from collections import deque
import copy

# Initialization
pygame.init()

# Screen Parameters
WIDTH, HEIGHT = 500, 550  # Extra space for the button
TILE_SIZE = WIDTH // 5
FONT = pygame.font.Font(None, 50)
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("5x5 Puzzle Solver")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (100, 100, 255)
GRAY = (200, 200, 200)

# Button Parameters
BUTTON_RECT = pygame.Rect(150, 510, 200, 30)

# Functions
def draw_puzzle(puzzle):
    """Draw the current state of the puzzle."""
    SCREEN.fill(WHITE)
    for i in range(5):
        for j in range(5):
            value = puzzle[i][j]
            if value != 0:
                rect = pygame.Rect(j * TILE_SIZE, i * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                pygame.draw.rect(SCREEN, BLUE, rect)
                pygame.draw.rect(SCREEN, BLACK, rect, 2)
                text = FONT.render(str(value), True, BLACK)
                text_rect = text.get_rect(center=(j * TILE_SIZE + TILE_SIZE // 2, i * TILE_SIZE + TILE_SIZE // 2))
                SCREEN.blit(text, text_rect)
    # Draw the Solve Button
    pygame.draw.rect(SCREEN, GRAY, BUTTON_RECT)
    button_text = FONT.render("Solve", True, BLACK)
    button_text_rect = button_text.get_rect(center=BUTTON_RECT.center)
    SCREEN.blit(button_text, button_text_rect)
    pygame.display.flip()

def is_solvable(puzzle):
    """Check if the puzzle is solvable."""
    flat_puzzle = [num for row in puzzle for num in row if num != 0]
    inversions = 0
    for i in range(len(flat_puzzle)):
        for j in range(i + 1, len(flat_puzzle)):
            if flat_puzzle[i] > flat_puzzle[j]:
                inversions += 1
    return inversions % 2 == 0

def get_neighbors(state):
    """Return the neighboring states of the current state."""
    x, y = [(r, c) for r in range(5) for c in range(5) if state[r][c] == 0][0]
    directions = [(-1, 0, "UP"), (1, 0, "DOWN"), (0, -1, "LEFT"), (0, 1, "RIGHT")]
    neighbors = []
    for dx, dy, move in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 5 and 0 <= ny < 5:
            new_state = copy.deepcopy(state)
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            neighbors.append((new_state, move))
    return neighbors

def bfs_solve(start, goal):
    """Solve the puzzle using BFS."""
    queue = deque([(start, [])])  # Each element is (state, path)
    visited = set()
    visited.add(tuple(tuple(row) for row in start))

    nodes = []  # To store the nodes of the graph
    node_id = 0  # Unique ID for each node

    while queue:
        current_state, path = queue.popleft()
        current_node_id = node_id
        node_id += 1

        # Add current node to the list
        last_move = path[-1][1] if path else None
        parent_id = path[-1][2] if path else None
        nodes.append([current_node_id, current_state, last_move, parent_id])

        # Check if goal is reached
        if current_state == goal:
            # Save nodes to file
            with open("./graphe_BFS/puzzle_graph.txt", "w") as f:
                for node in nodes:
                    f.write(f"{node[0]} :-- {node[1:]}\n")
            
            # Save the optimal path to 'cheminoptimal.txt'
            with open("./graphe_BFS/cheminoptimal.txt", "w") as f:
                f.write("Chemin vers solution :\n")
                for step in path:
                    # Writing in the specified format
                    f.write(f"{step[2]} : {step[0]} , {step[1]} , {step[2]}\n")

            # Return the sequence of configurations
            return [start] + [step[0] for step in path]

        # Process neighbors
        for neighbor, move in get_neighbors(current_state):
            state_tuple = tuple(tuple(row) for row in neighbor)
            if state_tuple not in visited:
                visited.add(state_tuple)
                queue.append((neighbor, path + [(neighbor, move, current_node_id)]))

    return None




def slide_tile(puzzle, pos):
    """Slide the tile at the given position if possible."""
    x, y = pos[1] // TILE_SIZE, pos[0] // TILE_SIZE
    empty_x, empty_y = [(r, c) for r in range(5) for c in range(5) if puzzle[r][c] == 0][0]
    if abs(x - empty_x) + abs(y - empty_y) == 1:
        puzzle[empty_x][empty_y], puzzle[x][y] = puzzle[x][y], puzzle[empty_x][empty_y]

# Initial and goal states
start_puzzle = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10],
    [11, 12, 13, 14, 15],
    [16, 17, 18, 19, 20],
    [21, 22, 23, 24, 0]
]

goal_puzzle = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10],
    [11, 12, 13, 14, 15],
    [16, 17, 18, 19, 20],
    [21, 22, 23, 24, 0]
]

# Main loop
running = True
solving = False
solution = None
index = 0
current_puzzle = copy.deepcopy(start_puzzle)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if not solving:
                if BUTTON_RECT.collidepoint(event.pos):
                    # Start solving
                    if is_solvable(current_puzzle):
                        solution = bfs_solve(current_puzzle, goal_puzzle)
                        if not solution:
                            print("No solution found.")
                            running = False
                        else:
                            solving = True
                            index = 0
                    else:
                        print("The puzzle is not solvable.")
                        running = False
                else:
                    slide_tile(current_puzzle, event.pos)

    if solving and solution:
        if index < len(solution):
            draw_puzzle(solution[index])
            index += 1
            pygame.time.wait(500)
        else:
            solving = False
            current_puzzle = copy.deepcopy(goal_puzzle)

    if not solving:
        draw_puzzle(current_puzzle)

pygame.quit()