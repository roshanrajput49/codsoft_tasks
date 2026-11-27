# CodSoft Task 4: Rock-Paper-Scissors (Best of Five)
import random

CHOICES = ("rock", "paper", "scissors")
WINNING_PAIRS = {
    ("rock", "scissors"),
    ("scissors", "paper"),
    ("paper", "rock"),
}


def play_match():
    user_score = 0
    computer_score = 0
    round_number = 0
    target_score = 3  # First player to 3 points wins a best-of-five match.

    print("\nNew match: first to 3 points wins (best of five).")
    print("Rules: rock beats scissors, scissors beats paper, paper beats rock.")
    print("Type r, p, or s to choose; q to end the match.\n")

    while user_score < target_score and computer_score < target_score:
        answer = input("Round {} - Your choice: ".format(round_number + 1)).strip().lower()
        shortcuts = {"r": "rock", "p": "paper", "s": "scissors"}
        user_choice = shortcuts.get(answer, answer)

        if user_choice in ("q", "quit"):
            print("Match ended early.")
            break
        if user_choice not in CHOICES:
            print("Invalid choice. Enter rock, paper, scissors, or q.")
            continue

        round_number += 1
        computer_choice = random.choice(CHOICES)
        print("You:", user_choice, "| Computer:", computer_choice)

        if user_choice == computer_choice:
            print("Round tied - no point awarded.")
        elif (user_choice, computer_choice) in WINNING_PAIRS:
            user_score += 1
            print("You win this round!")
        else:
            computer_score += 1
            print("Computer wins this round!")

        print("Score: You {} - {} Computer\n".format(user_score, computer_score))

    if user_score == target_score:
        print("You won the match! 🎉")
    elif computer_score == target_score:
        print("Computer won the match. Better luck next time!")
    print("Final score: You {} - {} Computer\n".format(user_score, computer_score))


def main():
    print("=== Rock-Paper-Scissors Challenge ===")
    while True:
        play_match()
        again = input("Play another match? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
