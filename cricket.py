import random
import time

def toss():
    print("Toss Time! Choose Heads or Tails.")
    choice = input("Enter H for Heads or T for Tails: ").strip().upper()
    toss_result = random.choice(['H', 'T'])
    print(f"Toss result: {'Heads' if toss_result == 'H' else 'Tails'}")
    
    if choice == toss_result:
        print("You won the toss!")
        while True:
            decision = input("Choose Bat or Bowl: ").strip().lower()
            if decision in ['bat', 'bowl']:
                return decision
            else:
                print("Invalid choice. Type 'bat' or 'bowl'.")
    else:
        print("Computer won the toss.")
        decision = random.choice(['bat', 'bowl'])
        print(f"Computer chooses to {decision}.")
        return 'bowl' if decision == 'bat' else 'bat'

def play_innings(batting_team):
    runs = 0
    balls = 0

    print(f"\n{batting_team.capitalize()} is batting now!")

    while True:
        user_input = input("Enter a number between 1 and 6: ")
        if not user_input.isdigit() or not 1 <= int(user_input) <= 6:
            print("Invalid input. Please enter a number between 1 and 6.")
            continue
        user_number = int(user_input)
        comp_number = random.randint(1, 6)

        print(f"{'You' if batting_team == 'player' else 'Computer'} chose {user_number}")
        print(f"{'Computer' if batting_team == 'player' else 'You'} chose {comp_number}")
        time.sleep(0.5)

        if user_number == comp_number:
            print("OUT!")
            break
        else:
            runs += user_number if batting_team == 'player' else comp_number
            balls += 1
            print(f"Runs: {runs} | Balls: {balls}\n")
    
    print(f"{batting_team.capitalize()} scored {runs} runs.\n")
    return runs

def cricket_game():
    print("🏏 Welcome to the Python Cricket Game!")
    choice = toss()

    if choice == 'bat':
        player_score = play_innings('player')
        comp_score = play_innings('computer')
    else:
        comp_score = play_innings('computer')
        player_score = play_innings('player')

    print("🏁 Match Result 🏁")
    if player_score > comp_score:
        print(f"You win by {player_score - comp_score} runs!")
    elif player_score < comp_score:
        print(f"Computer wins by {comp_score - player_score} runs!")
    else:
        print("It's a tie!")

if __name__ == "__main__":
    cricket_game()
