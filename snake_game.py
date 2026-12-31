import os
import random
import pygame

pygame.init()

WIDTH, HEIGHT = 500, 500
BLOCK = 20
BASE_FPS = 10
HIGHSCORE_FILE = "highscore.txt"

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 22, bold=True)
big_font = pygame.font.SysFont("Arial", 28, bold=True)


def load_high_score():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as f:
            content = f.read().strip()
            if content.isdigit():
                return int(content)
    return 0


def save_high_score(new_high):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(new_high))


def spawn_food(snake):
    while True:
        pos = [
            random.randrange(0, WIDTH, BLOCK),
            random.randrange(0, HEIGHT, BLOCK),
        ]
        if pos not in snake:
            return pos


def main():
    snake = [[100, 100], [80, 100], [60, 100]]
    direction = "RIGHT"
    food = spawn_food(snake)
    score = 0
    high_score = load_high_score()
    fps = BASE_FPS
    game_over = False
    paused = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p and not game_over:
                    paused = not paused
                elif not paused and not game_over:
                    if event.key == pygame.K_LEFT and direction != "RIGHT":
                        direction = "LEFT"
                    elif event.key == pygame.K_RIGHT and direction != "LEFT":
                        direction = "RIGHT"
                    elif event.key == pygame.K_UP and direction != "DOWN":
                        direction = "UP"
                    elif event.key == pygame.K_DOWN and direction != "UP":
                        direction = "DOWN"
                elif event.key == pygame.K_r and game_over:
                    main()
                    return

        if not game_over and not paused:
            head = list(snake[0])
            if direction == "UP":
                head[1] -= BLOCK
            elif direction == "DOWN":
                head[1] += BLOCK
            elif direction == "LEFT":
                head[0] -= BLOCK
            elif direction == "RIGHT":
                head[0] += BLOCK

            if (
                head[0] < 0
                or head[0] >= WIDTH
                or head[1] < 0
                or head[1] >= HEIGHT
                or head in snake
            ):
                game_over = True
                if score > high_score:
                    high_score = score
                    save_high_score(high_score)
            else:
                snake.insert(0, head)
                if head == food:
                    score += 10
                    fps += 0.5  # Speed up slightly with each bite
                    if score > high_score:
                        high_score = score
                        save_high_score(high_score)
                    food = spawn_food(snake)
                else:
                    snake.pop()

        # Draw background and food
        screen.fill((15, 15, 20))
        pygame.draw.rect(
            screen, (255, 60, 60), (food[0], food[1], BLOCK, BLOCK)
        )

        # Draw snake
        for i, seg in enumerate(snake):
            color = (0, 255, 100) if i == 0 else (0, 190, 75)
            pygame.draw.rect(screen, color, (seg[0], seg[1], BLOCK, BLOCK))

        # Top HUD (Score & High Score)
        score_text = font.render(
            f"Score: {score}   Best: {high_score}", True, (255, 255, 255)
        )
        screen.blit(score_text, (10, 10))

        if paused:
            pause_text = big_font.render(
                "PAUSED (Press P)", True, (255, 220, 60)
            )
            screen.blit(pause_text, (135, HEIGHT // 2 - 15))

        if game_over:
            over_text = big_font.render(
                "GAME OVER! Press R", True, (255, 80, 80)
            )
            screen.blit(over_text, (115, HEIGHT // 2 - 15))

        pygame.display.flip()
        clock.tick(fps)


if __name__ == "__main__":
    main()
    
