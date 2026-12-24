"""Игра «Змейка» с использованием Pygame."""
from random import choice, randint

import pygame

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH, GRID_HEIGHT = SCREEN_WIDTH // GRID_SIZE, SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP, DOWN, LEFT, RIGHT = (0, -1), (0, 1), (-1, 0), (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)
# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)
# Цвет яблока
APPLE_COLOR = (255, 0, 0)
# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Настройки игры:
SPEED = 20
SNAKE_UPDATE = pygame.USEREVENT
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)
clock = pygame.time.Clock()

DIRECTION_MAP = {
    (LEFT, pygame.K_UP): UP,
    (RIGHT, pygame.K_UP): UP,
    (LEFT, pygame.K_DOWN): DOWN,
    (RIGHT, pygame.K_DOWN): DOWN,
    (UP, pygame.K_LEFT): LEFT,
    (DOWN, pygame.K_LEFT): LEFT,
    (UP, pygame.K_RIGHT): RIGHT,
    (DOWN, pygame.K_RIGHT): RIGHT,
}


def handle_keys(game_object):
    """Handles keyboard and game events."""
    update_game = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

        if event.type == pygame.KEYDOWN:
            game_object.next_direction = DIRECTION_MAP.get(
                (game_object.direction, event.key),
                game_object.direction
            )

        if event.type == SNAKE_UPDATE:
            update_game = True

    return update_game


class GameObject:
    """Represents a base class for game objects."""

    def __init__(self, body_color=None):
        """Initializes the object with its positions and color."""
        self.position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.body_color = body_color

    def draw(self):
        """Draws the game object on the screen."""
        raise NotImplementedError(
            f'Метод draw() не реализован в классе {self.__class__.__name__}'
        )


class Apple(GameObject):
    """Represents the apple in the game."""

    def __init__(self, occupied_positions=None):
        """Initializes the apple with its position and color."""
        super().__init__(APPLE_COLOR)
        self.randomize_position(occupied_positions or [])

    def randomize_position(self, occupied_positions):
        """Generate a random position for the apple."""
        while True:

            self.position = (randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                             randint(0, GRID_HEIGHT - 1) * GRID_SIZE
                             )

            if self.position not in occupied_positions:
                break

    def draw(self):
        """Draw the apple on the game screen."""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect, 0, 9)


class Snake(GameObject):
    """Represents the snake in the game."""

    def __init__(self):
        """Initializes the snake with its starting positions and direction."""
        super().__init__(SNAKE_COLOR)
        self.reset()
        self.direction = RIGHT

    def move(self):
        """Move the snake one step forward."""
        head_x, head_y = self.get_head_position()
        direction_x, direction_y = self.direction

        self.position = (
            (head_x + direction_x * GRID_SIZE) % SCREEN_WIDTH,
            (head_y + direction_y * GRID_SIZE) % SCREEN_HEIGHT
        )

        self.positions.insert(0, self.position)

        if len(self.positions) > self.length:
            self.last = self.positions.pop()
        else:
            self.last = None

    def reset(self):
        """Returns the snake to its initial state."""
        self.positions = [self.position]
        self.length = 1
        self.direction = choice((UP, DOWN, LEFT, RIGHT))
        self.next_direction = None
        self.last = None

    def draw(self):
        """Draw all snake positions on the game screen."""
        for position in self.positions:
            rect = pygame.Rect(position, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, SNAKE_COLOR, rect, 0, 5)

        if self.last:
            rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, rect)

    def get_head_position(self):
        """Return the current position of the snake's head."""
        return self.positions[0]

    def update_direction(self):
        """Updates the snake's movement direction."""
        if self.next_direction is not None:
            self.direction = self.next_direction
            self.next_direction = None


def main():
    """Initializes the game and runs the main game loop."""
    pygame.display.set_caption('Змейка')

    snake = Snake()
    apple = Apple(snake.positions)

    pygame.time.set_timer(SNAKE_UPDATE, 200)

    while True:
        if handle_keys(snake):
            snake.update_direction()
            snake.move()

            if (snake.length >= 4
                    and snake.get_head_position() in snake.positions[1:]):
                snake.reset()
                screen.fill(BOARD_BACKGROUND_COLOR)
                apple.randomize_position(snake.positions)

            elif snake.get_head_position() == apple.position:
                snake.length += 1
                apple.randomize_position(snake.positions)

        apple.draw()
        snake.draw()

        pygame.display.update()
        clock.tick(SPEED)


if __name__ == '__main__':
    main()
