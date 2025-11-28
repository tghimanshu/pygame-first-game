# Future Plan

This document outlines the roadmap for the Flappy Bird Clone project. Phase 1 represents the current baseline implementation, while Phase 2 and beyond describe planned enhancements and features.

## Phase 1: Baseline (Completed)

The initial phase focused on establishing a working game loop and basic mechanics.

-   **Core Mechanics**:
    -   Game loop implementation.
    -   Player movement (gravity and jump).
    -   Obstacle generation and movement.
    -   Basic collision detection.
-   **Code Quality**:
    -   Refactoring procedural code into a `Game` class.
    -   Comprehensive documentation (docstrings) for all modules, classes, and methods.

## Phase 2: Enhancements (Planned)

The next phase aims to improve the user experience, visuals, and game depth.

### 1. User Interface (UI) Improvements
-   **Start Screen**: Add a menu screen with a "Start Game" button.
-   **Game Over Screen**: Display a "Game Over" message with the final score and a "Restart" button, instead of immediately resetting the state.
-   **On-Screen Score**: Render the score on the game window itself rather than printing to the console.

### 2. Gameplay Mechanics
-   **Randomized Pipes**: Randomize the vertical gap position of pipes to increase variety and difficulty.
-   **High Score**: Save and retrieve the high score locally.
-   **Difficulty Scaling**: Increase the game speed or decrease pipe spacing as the score increases.

### 3. Visuals and Audio
-   ** improved Sprites**: Replace the basic circle and rectangles with proper sprites for the bird and pipes.
-   **Background**: Add a scrolling background.
-   **Sound Effects**: Add sound effects for jumping, scoring, and crashing.
-   **Background Music**: Add a looping background track.

### 4. Code Architecture
-   **Asset Manager**: Create a dedicated class to handle loading and caching of images and sounds.
-   **Configuration**: Move hardcoded values (screen size, colors, physics constants) into a configuration file.
