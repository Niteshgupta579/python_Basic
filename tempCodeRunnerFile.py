import tkinter as tk
import random

# Game configuration
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20
DELAY = 100  # milliseconds

# Direction constants
DIRECTIONS = {
    "Up": (0, -1),
    "Down": (0, 1),
    "Left": (-1, 0),
    "Right": (1, 0)
}

class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Snake Game")

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()

        self.reset_game()

        self.root.bind("<KeyPress>", self.change_direction)
        self.run_game()

    def reset_game(self):
        self.snake = [(5, 5), (4, 5), (3, 5)]
        self.direction = "Right"
        self.food = self.place_food()
        self.game_over = False
        self.score = 0

    def place_food(self):
        while True:
            x = random.randint(0, (WIDTH // CELL_SIZE) - 1)
            y = random.randint(0, (HEIGHT // CELL_SIZE) - 1)
            if (x, y) not in self.snake:
                return (x, y)

    def change_direction(self, event):
        new_dir = event.keysym
        opposites = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}
        if new_dir in DIRECTIONS and new_dir != opposites.get(self.direction):
            self.direction = new_dir

    def move_snake(self):
        head_x, head_y = self.snake[0]
        dx, dy = DIRECTIONS[self.direction]
        new_head = (head_x + dx, head_y + dy)

        # Collision detection
        if (new_head in self.snake or
            new_head[0] < 0 or new_head[1] < 0 or
            new_head[0] >= WIDTH // CELL_SIZE or
            new_head[1] >= HEIGHT // CELL_SIZE):
            self.game_over = True
            return

        self.snake = [new_head] + self.snake

        if new_head == self.food:
            self.score += 1
            self.food = self.place_food()
        else:
            self.snake.pop()

    def draw(self):
        self.canvas.delete("all")
        # Draw snake
        for x, y in self.snake:
            x1 = x * CELL_SIZE
            y1 = y * CELL_SIZE
            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE
            self.canvas.create_rectangle(x1, y1, x2, y2, fill="green")

        # Draw food
        fx, fy = self.food
        x1 = fx * CELL_SIZE
        y1 = fy * CELL_SIZE
        x2 = x1 + CELL_SIZE
        y2 = y1 + CELL_SIZE
        self.canvas.create_oval(x1, y1, x2, y2, fill="red")

        # Draw score
        self.canvas.create_text(50, 10, text=f"Score: {self.score}", fill="white", anchor="nw")

    def run_game(self):
        if not self.game_over:
            self.move_snake()
            self.draw()
            self.root.after(DELAY, self.run_game)
        else:
            self.canvas.create_text(WIDTH / 2, HEIGHT / 2, text="Game Over",
                                    fill="white", font=("Arial", 24))

# Run the game
root = tk.Tk()
game = SnakeGame(root)
root.mainloop()
