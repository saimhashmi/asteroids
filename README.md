# Asteroids

A classic Asteroids arcade game built in Python using [Pygame](https://www.pygame.org/).

## Features

- **Player Ship**: Steer, accelerate with inertia, and shoot lasers.
- **Dynamic Asteroid Field**: Asteroids spawn off-screen with varying sizes and velocities.
- **Splitting Asteroids**: Larger asteroids break into smaller, faster pieces when shot.
- **Collision Detection**: Precise circle-based collision detection between shots, asteroids, and the player.

## Prerequisites

- Python 3.10+
- Pygame

## Installation

1. Clone or download the repository.
2. Create and activate a virtual environment (recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
3. Install dependencies:
   '''bash
   pip install pygame
   '''

## Running the Game

Run the main game loop from the root directory:
'''bash
python main.py
'''

## Controls

- **A / D** (or **Left / Right Arrow**): Rotate ship

- **W / S** (or **Up / Down Arrow**): Move forward / backward

- **Spacebar**: Fire shot


You can customize the controls section or prerequisites depending on how you set up keybindings or package managers (like `uv` or `pip`).