import random
import time

player_score = 0
computer_score = 0
rounds = 1
choices = ["rock", "paper", "scissors"]

def decide_winner(player, computer):
    if player == computer:
        return "draw"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        return "player"
    else:
        return "computer"

while rounds <= 5:
    print(f"\nRound {rounds}")
    player_choice = input("Enter rock, paper or scissors: ").lower()

    if player_choice not in choices:
        print("Invalid choice! Try again.")
        continue

    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")

    result = decide_winner(player_choice, computer_choice)

    if result == "player":
        print("You win this round!")
        player_score += 1
    elif result == "computer":
        print("Computer wins this round!")
        computer_score += 1
    else:
        print("It's a draw!")

    print(f"Score => You: {player_score} | Computer: {computer_score}")
    rounds += 1

print("\nFinal Results:")
print(f"You: {player_score} | Computer: {computer_score}")

if player_score > computer_score:
    print("You are the overall winner!")
elif computer_score > player_score:
    print("Computer wins the game!")
else:
    print("It's a tie!")

answer = input("\nDo you want to play again? (yes/no): ").lower()

if answer == "yes":
    player_score = 0
    computer_score = 0
    rounds = 1
    while rounds <= 5:
        print(f"\nRound {rounds}")
        player_choice = input("Enter rock, paper or scissors: ").lower()
        if player_choice not in choices:
            print("Invalid choice! Try again.")
            continue
        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")
        result = decide_winner(player_choice, computer_choice)
        if result == "player":
            print("You win this round!")
            player_score += 1
        elif result == "computer":
            print("Computer wins this round!")
            computer_score += 1
        else:
            print("It's a draw!")
        print(f"Score => You: {player_score} | Computer: {computer_score}")
        rounds += 1

    print("\nFinal Results:")
    print(f"You: {player_score} | Computer: {computer_score}")
    if player_score > computer_score:
        print("You are the overall winner!")
    elif computer_score > player_score:
        print("Computer wins the game!")
    else:
        print("It's a tie!")
else:
    print("Thanks for playing!")