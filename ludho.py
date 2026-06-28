import tkinter as tk
import random

class LudoGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Ludo Game")

        self.canvas = tk.Canvas(root, width=600, height=600, bg='white')
        self.canvas.pack()

        self.positions = [50 + i * 50 for i in range(10)]  # 10-step linear path
        self.player_pos = [0, 0]  # starting positions for Player 1 and 2
        self.tokens = []

        # Draw static board path
        self.draw_path()

        # Draw player tokens
        self.tokens.append(self.canvas.create_oval(45, 520, 65, 540, fill="red", tags="player1"))
        self.tokens.append(self.canvas.create_oval(45, 560, 65, 580, fill="blue", tags="player2"))

        self.current_player = 0

        # Dice and Turn label
        self.label = tk.Label(root, text="Player 1's Turn", font=("Arial", 16))
        self.label.pack(pady=10)

        self.dice_button = tk.Button(root, text="Roll Dice", font=("Arial", 14), command=self.roll_dice)
        self.dice_button.pack()

        self.dice_label = tk.Label(root, text="", font=("Arial", 14))
        self.dice_label.pack()

    def draw_path(self):
        for i in range(10):
            x = 50 + i * 50
            self.canvas.create_rectangle(x, 500, x + 50, 550, outline="black", fill="lightgray")

    def roll_dice(self):
        roll = random.randint(1, 6)
        self.dice_label.config(text=f"Dice: {roll}")

        player = self.current_player
        new_pos = self.player_pos[player] + roll

        if new_pos < 10:  # Don't move if exceeds path
            self.player_pos[player] = new_pos
            x = self.positions[new_pos]

            y = 520 if player == 0 else 560
            self.canvas.coords(self.tokens[player], x - 5, y, x + 15, y + 20)

            if new_pos == 9:
                self.label.config(text=f"Player {player + 1} Wins!")
                self.dice_button.config(state=tk.DISABLED)
                return

        self.current_player = 1 - self.current_player
        self.label.config(text=f"Player {self.current_player + 1}'s Turn")

# Run the game
if __name__ == "__main__":
    root = tk.Tk()
    game = LudoGame(root)
    root.mainloop()
