import tkinter as tk
from tkinter import messagebox

def check_winner():
    global winner
    # All possible winning combinations
    for combo in [[0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
                  [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
                  [0, 4, 8], [2, 4, 6]]:            # diagonals
        if (buttons[combo[0]]["text"] == buttons[combo[1]]["text"] ==
            buttons[combo[2]]["text"] != ""):
            # Highlight winning buttons
            for index in combo:
                buttons[index].config(bg="green")
            messagebox.showinfo("Tic-Tac-Toe", f"Player {buttons[combo[0]]['text']} wins!")
            winner = True
            return

def button_click(index):
    global winner
    if buttons[index]["text"] == "" and not winner:
        buttons[index]["text"] = current_player
        check_winner()
        if not winner:
            toggle_player()

def toggle_player():
    global current_player
    current_player = "x" if current_player == "o" else "o"
    label.config(text=f"Player {current_player}'s turn")

# Initialize main window
root = tk.Tk()
root.title("Tic-Tac-Toe")

# Game variables
current_player = "x"
winner = False

# Create label
label = tk.Label(root, text=f"Player {current_player}'s turn", font=("normal", 16))
label.grid(row=0, column=0, columnspan=3)

# Create buttons
buttons = []
for i in range(9):
    button = tk.Button(root, text="", font=("normal", 25), width=5, height=2,
                       command=lambda i=i: button_click(i))
    button.grid(row=(i // 3) + 1, column=i % 3)  # +1 to leave room for the label
    buttons.append(button)

# Start GUI loop
root.mainloop()
