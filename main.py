"""
Flappy Bird Clone Module.

This module contains a simple Flappy Bird clone implemented using Pygame.
It defines the main Game class which handles the game loop, user input,
rendering, and game logic.

Typical usage example:

  if __name__ == "__main__":
      game = Game()
      game.run()
"""

import sys
import pygame


class Game:
    """
    A class to represent the Flappy Bird game.

    This class manages the game state, initialization of Pygame,
    handling of user inputs, updating game physics, and rendering
    the game elements to the screen.

    Attributes:
        width (int): The width of the game window.
        height (int): The height of the game window.
        fps (int): The target frames per second for the game loop.
        x (int): The player's current x-coordinate.
        y (int): The player's current y-coordinate.
        velocity (int): The speed at which the player moves vertically.
        jump_velocity (int): The upward speed when the player jumps.
        pipe_x (int): The current x-coordinate of the obstacle pipes.
        score (int): The current game score.
        font (pygame.font.Font): The font used for rendering text.
        text (pygame.Surface): The rendered text surface.
        text_rect (pygame.Rect): The rectangle for the text surface.
        screen (pygame.Surface): The main display surface.
        clock (pygame.time.Clock): The clock to manage game updates.
        pipe_image (pygame.Surface): The image used for the pipe/background element.
        running (bool): A flag indicating whether the game loop is active.
    """

    def __init__(self, width: int = 480, height: int = 360, fps: int = 60) -> None:
        """
        Initialize the Game instance.

        Sets up the Pygame environment, initializes game variables,
        loads resources, and creates the display window.

        Args:
            width (int, optional): The width of the window. Defaults to 480.
            height (int, optional): The height of the window. Defaults to 360.
            fps (int, optional): Target frames per second. Defaults to 60.
        """
        pygame.init()
        self.width = width
        self.height = height
        self.fps = fps

        # Game state variables
        self.x = 150
        self.y = 5
        self.velocity = 2
        self.jump_velocity = 6
        self.pipe_x = self.width
        self.score = 0

        # Colors
        self.black = (0, 0, 0)
        self.white = (255, 255, 255)

        # Font setup
        # Note: Original code used size 2 which is very small. Preserving as is.
        self.font = pygame.font.SysFont('Serif', 2)
        self.text = self.font.render(str("yo"), True, self.white, self.black)
        self.text_rect = self.text.get_rect()
        self.text_rect.x = 0
        self.text_rect.y = 0

        # Display setup
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("First PyGame")
        self.clock = pygame.time.Clock()

        # Load resources
        try:
            self.pipe_image = pygame.image.load("pipe.png")
        except FileNotFoundError:
            # Fallback if image is missing, though file list shows it exists
            self.pipe_image = pygame.Surface((50, 50))
            self.pipe_image.fill(self.white)

        self.running = True

    def handle_input(self) -> None:
        """
        Handle user input events.

        Processes keyboard presses to move the player and system events
        like closing the window.
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                pygame.quit()
                sys.exit()

        key = pygame.key.get_pressed()

        # Basic 4 Directional Movements
        if key[pygame.K_UP]:
            self.y -= self.velocity
        if key[pygame.K_DOWN]:
            self.y += self.velocity
        if key[pygame.K_LEFT]:
            self.x -= self.velocity
        if key[pygame.K_RIGHT]:
            self.x += self.velocity
        if key[pygame.K_SPACE]:
            self.y -= self.jump_velocity

    def update(self) -> tuple[pygame.Rect, pygame.Rect, pygame.Rect]:
        """
        Update the game state.

        Applies gravity (constant downward movement), updates pipe positions,
        resets pipes when they go off-screen, and creates the player and pipe
        objects for collision detection.

        Returns:
            tuple[pygame.Rect, pygame.Rect, pygame.Rect]: A tuple containing
            the player's rect (ball) and the two pipe rects (pipe_1, pipe_2).
        """
        # Apply constant downward velocity (gravity simulation)
        self.y += self.velocity

        # Update pipe position
        self.pipe_x -= 2
        if self.pipe_x < -40:
            self.pipe_x = self.width

        # Check score increment condition
        # Original logic: if pipe_1.x == 100.
        # Since pipe moves by 2, checking equality might be risky if it skips 100,
        # but preserving original logic.
        if self.pipe_x == 100:
            print(self.score)
            self.score += 1

        # We return the rects for drawing and collision detection
        # Logic is intertwined in original, separating slightly here.

        # Define obstacles
        pipe_1_rect = pygame.Rect(self.pipe_x, 0, 40, 100)
        pipe_2_rect = pygame.Rect(self.pipe_x, 250, 40, 100)

        # Define player (conceptually a circle, but simplified rect for return if needed,
        # though original collision uses circle draw return which is a rect bounding box)
        # We will return the rect that pygame.draw.circle would return.
        # pygame.draw.circle returns a Rect bounding the circle.
        # Center is (x, y), radius is 5.
        player_rect = pygame.Rect(self.x - 5, self.y - 5, 10, 10)

        return player_rect, pipe_1_rect, pipe_2_rect

    def check_collisions(self, player_rect: pygame.Rect, pipes: list[pygame.Rect]) -> None:
        """
        Check for collisions between the player and obstacles.

        If a collision is detected, the game state is reset (score to 0,
        player position reset).

        Args:
            player_rect (pygame.Rect): The bounding rectangle of the player.
            pipes (list[pygame.Rect]): A list of obstacle rectangles.
        """
        if player_rect.collidelistall(pipes):
            self.pipe_x = self.width
            self.score = 0
            self.y = 5

    def draw(self, pipe_1_rect: pygame.Rect, pipe_2_rect: pygame.Rect) -> None:
        """
        Render game elements to the screen.

        Clears the screen, draws the obstacles and the player, and updates the display.

        Args:
            pipe_1_rect (pygame.Rect): The rectangle for the top pipe.
            pipe_2_rect (pygame.Rect): The rectangle for the bottom pipe.
        """
        # Fill screen
        self.screen.fill(self.black)

        # Draw obstacles
        pygame.draw.rect(self.screen, self.white, pipe_1_rect)
        pygame.draw.rect(self.screen, self.white, pipe_2_rect)

        # Draw player
        pygame.draw.circle(self.screen, self.white, (self.x, self.y), 5)

        # Draw the pipe image (background/overlay element from original code)
        # Original code: screen.blit(pipe, pipe.get_rect())
        self.screen.blit(self.pipe_image, self.pipe_image.get_rect())

        # Update display
        pygame.display.update()

    def run(self) -> None:
        """
        Start the main game loop.

        This method continues to run until the game is closed. It orchestrates
        input handling, state updates, collision checks, and rendering.
        """
        while self.running:
            self.handle_input()
            player_rect, pipe_1, pipe_2 = self.update()
            self.check_collisions(player_rect, [pipe_1, pipe_2])
            self.draw(pipe_1, pipe_2)
            self.clock.tick(self.fps)


if __name__ == "__main__":
    game = Game()
    game.run()
