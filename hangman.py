import random

def hangman_game_compact():
    word_list = ["python", "google", "coding", "script", "laptop"]
    chosen_word = random.choice(word_list)
    
    display = ["_"] * len(chosen_word)
    guessed_letters = set() 
    lives = 6
    
    print("--- Compact Hangman ---")
    print(f"Word: {' '.join(display)} | Lives: {lives}")

    while "_" in display and lives > 0:
        guess = input("Guess a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha() or guess in guessed_letters:
            print("Invalid or repeated guess. Try again.")
            continue
            
        guessed_letters.add(guess)
        if guess in chosen_word:
            for i in range(len(chosen_word)):
                if chosen_word[i] == guess:
                    display[i] = guess
        else:
            lives -= 1
            print(f"Incorrect guess! You lost 1 life.")

        print(f"\nWord: {' '.join(display)} | Lives: {lives} | Guessed: {', '.join(sorted(list(guessed_letters)))}")

    # Final result (Game Over Check)
    # Key Concept: if-else
    if "_" not in display:
        print(f"\n CONGRATULATIONS! YOU WIN! The word was: **{chosen_word.upper()}**")
    else:
        print(f"\n GAME OVER! YOU LOSE! The word was: **{chosen_word.upper()}**")

if __name__ == "__main__":
    hangman_game_compact()