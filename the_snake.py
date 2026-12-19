from random import randint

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


def handle_keys(event, game_object):
    """Handles keyboard events and changes the object's direction."""
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_UP and game_object.direction != DOWN:
            game_object.next_direction = UP
        elif event.key == pygame.K_DOWN and game_object.direction != UP:
            game_object.next_direction = DOWN
        elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
            game_object.next_direction = LEFT
        elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
            game_object.next_direction = RIGHT


class GameObject:
    """Represents a base class for game objects."""

    def __init__(self, position, body_color):
        """Initializes the object with its position and color."""
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Draws the game object on the screen."""
        pass


class Apple(GameObject):
    """Represents the apple in the game."""

    def __init__(self, position):
        """Initializes the apple with its position and color."""
        super().__init__(position, APPLE_COLOR)
        self.body_color = APPLE_COLOR

    def randomize_position(self, snake):
        """Generates a random position for the apple."""
        while True:
            x = randint(0, GRID_WIDTH - 1)
            y = randint(0, GRID_HEIGHT - 1)

            position = (x, y)

            if position not in snake.position:
                return position

    def draw(self, screen):
        """Draws the apple on the game screen."""
        apple = pygame.Rect(self.position[0] * GRID_SIZE,
                            self.position[1] * GRID_SIZE, GRID_SIZE,
                            GRID_SIZE)
        pygame.draw.rect(screen, self.body_color, apple, 0, 9)


class Snake(GameObject):
    """Represents the snake in the game."""

    def __init__(self, position):
        """Initializes the snake with its starting position and direction."""
        super().__init__(position, SNAKE_COLOR)

        self.start_position = position.copy()
        self.position = position.copy()  # список кортежей
        self.length = len(self.position)
        self.direction = RIGHT
        self.next_direction = RIGHT

    def move(self, grow=False):
        """Calculates the coordinates for the snake."""
        new_head = self.get_next_head_position()

        if grow:
            self.position = [new_head] + self.position
        else:
            self.position = [new_head] + self.position[:-1]

        self.length = len(self.position)

    def get_next_head_position(self):
        """Returns the next position of the snake's head."""
        head_x, head_y = self.get_head_position()

        return (
            (head_x + self.direction[0]) % GRID_WIDTH,
            (head_y + self.direction[1]) % GRID_HEIGHT
        )

    def reset(self):
        """Returns the snake to its initial state."""
        self.position = self.start_position.copy()
        self.length = len(self.position)
        self.direction = RIGHT
        self.next_direction = RIGHT

    def check_collision(self, next_position, grow=False):
        """Checks whether the snake collides with itself."""
        if grow:
            body = self.position[1:]
        else:
            body = self.position[1:-1]

        return next_position in body

    def draw(self, screen):
        """Draws all snake segments on the game screen."""
        for segment in self.position:
            segment_rect = (segment[0] * GRID_SIZE, segment[1] * GRID_SIZE,
                            GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(screen, SNAKE_COLOR, segment_rect, 0, 5)

    def get_head_position(self):
        """Returns the current position of the snake's head."""
        return self.position[0]

    def update_direction(self):
        """Updates the snake's movement direction."""
        self.direction = self.next_direction


def draw_board(screen):
    """Draws the border around the game field."""
    pygame.draw.rect(
        screen,
        BORDER_COLOR,
        (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT),
        2
    )


def main():
    """Initializes the game and runs the main game loop."""
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)
    pygame.display.set_caption('Змейка')

    snake = Snake([(5, 5), (4, 5), (3, 5)])
    apple = Apple((0, 0))
    apple.position = apple.randomize_position(snake)

    pygame.time.set_timer(SNAKE_UPDATE, 200)
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

            handle_keys(event, snake)

            if event.type == SNAKE_UPDATE:
                snake.update_direction()

                next_position = snake.get_next_head_position()
                grow = next_position == apple.position

                if snake.check_collision(next_position, grow):
                    snake.reset()
                    apple.position = apple.randomize_position(snake)
                else:
                    snake.move(grow=grow)

                    if grow:
                        apple.position = apple.randomize_position(snake)

        screen.fill(BOARD_BACKGROUND_COLOR)
        apple.draw(screen)
        snake.draw(screen)
        draw_board(screen)

        pygame.display.update()
        clock.tick(SPEED)


if __name__ == '__main__':
    main()
