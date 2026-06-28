import tkinter as tk
import random

class CricketGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Tkinter Cricket Game")

        self.score = 0
        self.balls = 0
        self.out = False

        self.label_title = tk.Label(root, text="🏏 Tkinter Cricket Match", font=("Arial", 18, "bold"))
        self.label_title.pack(pady=10)

        self.label_status = tk.Label(root, text="Choose a number (1 to 6):", font=("Arial", 14))
        self.label_status.pack()

        self.label_score = tk.Label(root, text="Score: 0 | Balls: 0", font=("Arial", 14))
        self.label_score.pack(pady=10)

        self.button_frame = tk.Frame(root)
        self.button_frame.pack()

        # Create number buttons
        for i in range(1, 7):
            btn = tk.Button(self.button_frame, text=str(i), font=("Arial", 14), width=4,
                            command=lambda x=i: self.play_turn(x))
            btn.grid(row=0, column=i-1, padx=5, pady=5)

        self.restart_button = tk.Button(root, text="Restart", font=("Arial", 12),
                                        command=self.restart_game, state=tk.DISABLED)
        self.restart_button.pack(pady=10)

    def play_turn(self, player_choice):
        if self.out:
            return

        comp_choice = random.randint(1, 6)
        self.balls += 1

        if player_choice == comp_choice:
            self.label_status.config(text=f"You're OUT! (Computer bowled {comp_choice})")
            self.out = True
            self.restart_button.config(state=tk.NORMAL)
        else:
            self.score += player_choice
            self.label_status.config(
                text=f"You chose {player_choice}, Computer bowled {comp_choice}. Keep going!")

        self.label_score.config(text=f"Score: {self.score} | Balls: {self.balls}")

    def restart_game(self):
        self.score = 0
        self.balls = 0
        self.out = False
        self.label_score.config(text="Score: 0 | Balls: 0")
        self.label_status.config(text="Choose a number (1 to 6):")
        self.restart_button.config(state=tk.DISABLED)


# Create and run the game
if __name__ == "__main__":
    root = tk.Tk()
    game = CricketGame(root)
    root.mainloop()
