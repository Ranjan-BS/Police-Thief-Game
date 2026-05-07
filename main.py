import pygame, heapq, random

# SETTINGS
WIDTH = 600
ROWS = 20
CELL = WIDTH // ROWS

WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
BLUE = (0,0,255)

pygame.init()
win = pygame.display.set_mode((WIDTH, WIDTH))
pygame.display.set_caption("Police vs Thief AI")

font = pygame.font.SysFont("Arial", 25)
clock = pygame.time.Clock()

# HEURISTIC
def h(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

# A* ALGORITHM
def astar(start, goal, obstacles):
    open_set = []
    heapq.heappush(open_set, (0, start))

    came = {}
    g = {start: 0}

    while open_set:
        current = heapq.heappop(open_set)[1]

        if current == goal:
            path = []

            while current in came:
                path.append(current)
                current = came[current]

            return path[::-1]

        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            neighbor = (current[0]+dx, current[1]+dy)

            if (0 <= neighbor[0] < ROWS and
                0 <= neighbor[1] < ROWS and
                neighbor not in obstacles):

                temp = g[current] + 1

                if neighbor not in g or temp < g[neighbor]:
                    came[neighbor] = current
                    g[neighbor] = temp

                    f = temp + h(neighbor, goal)

                    heapq.heappush(open_set, (f, neighbor))

    return []

# OBSTACLES
obstacles = set()

for _ in range(50):
    obstacles.add((random.randint(0,19), random.randint(0,19)))

# PLAYER & AI
thief = [0,0]
police = [15,15]

score = 0
paused = False
run = True

# GAME LOOP
while run:

    clock.tick(10)
    win.fill(WHITE)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            run = False

        # PAUSE BUTTON
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                paused = not paused

    if not paused:

        # PLAYER MOVEMENT
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            thief[0] -= 1

        if keys[pygame.K_RIGHT]:
            thief[0] += 1

        if keys[pygame.K_UP]:
            thief[1] -= 1

        if keys[pygame.K_DOWN]:
            thief[1] += 1

        # BOUNDARY CHECK
        thief[0] = max(0, min(ROWS-1, thief[0]))
        thief[1] = max(0, min(ROWS-1, thief[1]))

        # AI MOVEMENT
        path = astar(tuple(police), tuple(thief), obstacles)

        if path:
            police = list(path[0])
            score += 1

        # GAME OVER
        if police == thief:
            print("GAME OVER")
            print("SCORE:", score)
            pygame.time.delay(2000)
            run = False

    # DRAW GRID
    for i in range(ROWS):
        for j in range(ROWS):

            pygame.draw.rect(
                win,
                BLACK,
                (i*CELL, j*CELL, CELL, CELL),
                1
            )

    # DRAW OBSTACLES (ONLY FOR AI)
    for obs in obstacles:

        pygame.draw.rect(
            win,
            BLACK,
            (obs[0]*CELL, obs[1]*CELL, CELL, CELL)
        )

    # DRAW THIEF
    pygame.draw.rect(
        win,
        BLUE,
        (thief[0]*CELL, thief[1]*CELL, CELL, CELL)
    )

    # DRAW POLICE
    pygame.draw.rect(
        win,
        RED,
        (police[0]*CELL, police[1]*CELL, CELL, CELL)
    )

    # SCORE
    text = font.render(f"Score: {score}", True, BLACK)
    win.blit(text, (10,10))

    # PAUSE TEXT
    pause_text = font.render("Press P to Pause", True, BLACK)
    win.blit(pause_text, (350,10))

    # PAUSED SCREEN
    if paused:
        paused_text = font.render("GAME PAUSED", True, RED)
        win.blit(paused_text, (220,280))

    pygame.display.update()

pygame.quit()