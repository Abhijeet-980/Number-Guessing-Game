# -------------------------------------------------------------
# Number Guessing Game 🎮
# -------------------------------------------------------------
# This is a fun number guessing game where:
# - The computer randomly picks a number between 1 and 100.
# - You try to guess the number in as few attempts as possible.
# - After 3 wrong guesses, you’ll get a hint about whether the
#   number is odd or even. After 5 wrong guesses, you’ll get a
#   range hint.
# - Type 'exit' anytime to quit the current round.
# - Your wins, losses, streak, and best score are saved locally
#   in "highscore.txt" for tracking your progress.
# -------------------------------------------------------------

import random
import time
import os

SCORE_FILE = "highscore.txt"

# ---------- Utility Functions ----------
def clear_screen():
    """Clears the console for a cleaner interface."""
    os.system('cls' if os.name == 'nt' else 'clear')

def load_scores():
    """Loads high score, wins, losses, and streak from the file safely."""
    if not os.path.exists(SCORE_FILE):
        return {"high_score": None, "wins": 0, "losses": 0, "streak": 0}

    try:
        with open(SCORE_FILE, "r") as file:
            data = file.read().strip().split(",")
            if len(data) == 4:
                return {
                    "high_score": int(data[0]) if data[0] != "None" else None,
                    "wins": int(data[1]),
                    "losses": int(data[2]),
                    "streak": int(data[3])
                }   
            else:
                raise ValueError("Corrupted data")
    except (ValueError, IOError):
        print("⚠️ Error loading scores. Resetting to defaults.")
        return {"high_score": None, "wins": 0, "losses": 0, "streak": 0}

def save_scores(scores):
    """Saves high score, wins, losses, and streak to the file safely."""
    try:
        with open(SCORE_FILE, "w") as file:
            file.write(f"{scores['high_score']},{scores['wins']},{scores['losses']},{scores['streak']}")
    except IOError:
        print("❌ Error saving scores. Progress will not be saved.")

def display_title(scores):
    """Displays game title and current stats."""
    print("=" * 50)
    print(" 🎮  WELCOME TO THE NUMBER GUESSING GAME  🎮 ".center(50))
    print("=" * 50)
    print(f"🏆 High Score: {scores['high_score'] if scores['high_score'] else 'None'} attempts")
    print(f"✅ Wins: {scores['wins']}   ❌ Losses: {scores['losses']}   🔥 Streak: {scores['streak']}")
    print("-" * 50)

def display_instructions():
    """Shows game instructions."""
    print("\n📜 Instructions:")
    print("1️⃣ The computer picks a random number between 1 and 100.")
    print("2️⃣ Guess the number in as few attempts as possible.")
    print("3️⃣ After 3 wrong guesses, you'll start getting hints.")
    print("4️⃣ Type 'exit' to quit the round anytime.")
    print("-" * 50)

def get_guess():
    """Prompts user for a valid guess or exit command."""
    while True:
        guess = input("\n🎯 Enter your guess (1-100): ").strip()
        if guess.lower() == "exit":
            return "exit"
        if guess.isdigit():
            num = int(guess)
            if 1 <= num <= 100:
                return num
        print("❌ Invalid input! Please enter a number between 1 and 100 or 'exit'.")

# ---------- Hint System ----------
def provide_hint(secret_number, attempts):
    """Provides helpful hints based on attempts."""
    if attempts == 3:
        print("💡 Hint: The number is " + ("even." if secret_number % 2 == 0 else "odd."))
    elif attempts == 5:
        low = max(1, secret_number - 10)
        high = min(100, secret_number + 10)
        print(f"💡 Hint: The number is between {low} and {high}.")

# ---------- Game Logic ----------
def play_game(scores):
    """Plays one round and updates scores."""
    try:
        number_to_guess = random.randint(1, 100)
        attempts = 0
        start_time = time.time()

        while True:
            guess = get_guess()
            if guess == "exit":
                print("\n👋 Round exited! Streak reset to 0.")
                scores["losses"] += 1
                scores["streak"] = 0
                return scores

            attempts += 1

            # Provide hints at 3rd and 5th wrong guess
            provide_hint(number_to_guess, attempts)

            if guess < number_to_guess:
                print("📉 Too Low! Try again.")
            elif guess > number_to_guess:
                print("📈 Too High! Try again.")
            else:
                time_taken = round(time.time() - start_time, 2)
                print("\n🎉 Congratulations! 🎉")
                print(f"✅ You guessed the number in {attempts} attempts and {time_taken} seconds! ⏱️")
                scores["wins"] += 1
                scores["streak"] += 1

                if scores["high_score"] is None or attempts < scores["high_score"]:
                    scores["high_score"] = attempts
                    print("🏆 New High Score! 🏆")
                else:
                    print(f"🔥 Current Win Streak: {scores['streak']} 🔥")
                return scores
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        print("⚠️ Ending this round safely without updating scores.")
        return scores

# ---------- Main Function ----------
def main():
    try:
        scores = load_scores()

        while True:
            clear_screen()
            display_title(scores)
            display_instructions()

            scores = play_game(scores)
            save_scores(scores)

            while True:
                choice = input("\n🔄 Do you want to play again? (Y/N): ").strip().lower()
                if choice in ["y", "yes"]:
                    break
                elif choice in ["n", "no"]:
                    print("\n✨ Final Stats:")
                    print(f"🏆 High Score: {scores['high_score'] if scores['high_score'] else 'None'} attempts")
                    print(f"✅ Wins: {scores['wins']}   ❌ Losses: {scores['losses']}   🔥 Streak: {scores['streak']}")
                    print("\n👋 Thanks for playing! See you next time!")
                    return
                else:
                    print("⚠️ Invalid input! Please type 'Y' for Yes or 'N' for No.")
    except KeyboardInterrupt:
        print("\n\n🚪 Game interrupted by user. Exiting safely...")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\nGame shutting down safely...")

if __name__ == "__main__":
    main()
