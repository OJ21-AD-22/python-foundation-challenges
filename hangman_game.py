def play_hangman(word, guesses, max_attempts):
    display = ["_"] * len(word)
    wrong_guesses = []
    correct_guesses = set()
    
    for guess in guesses:
        if guess in correct_guesses or guess in wrong_guesses:
            continue
        if guess in word:
            correct_guesses.add(guess)
            for i in range(len(word)):
                if word[i] == guess:
                    display[i] = guess
            if "_" not in display:
                return ("won", "".join(display), wrong_guesses)
        else:
            wrong_guesses.append(guess)
            if len(wrong_guesses) >= max_attempts:
                return ("lost", "".join(display), wrong_guesses)
    return ("playing", "".join(display), wrong_guesses)

print(play_hangman("hangman", ["h", "a", "n", "g", "m", "z"], 5))
