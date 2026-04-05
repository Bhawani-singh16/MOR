import random

def play_game():
    players = {1: "You", 2: "Player 2", 3: "Player 3", 4: "Player 4"}
    round_num = 1
    max_number = 4

    while len(players) > 2:
        print(f"\n{'='*40}")
        print(f"  ROUND {round_num} — {len(players)} players, guess 1 to {max_number}")
        print(f"  Players still in: {', '.join(players.values())}")
        print(f"{'='*40}")

        guesses = {}
        while True:
            try:
                g = int(input(f"Your guess (1-{max_number}): "))
                if 1 <= g <= max_number:
                    guesses[1] = g
                    break
                else:
                    print(f"Please enter a number between 1 and {max_number}.")
            except ValueError:
                print("Invalid input.")

        for pid in list(players.keys()):
            if pid != 1:
                guesses[pid] = random.randint(1, max_number)
                print(f"{players[pid]} guessed: {guesses[pid]}")

        print(f"\nYour guess: {guesses[1]}")

        from collections import Counter
        counts = Counter(guesses.values())
        majority = counts.most_common(1)[0][0]

        imposters = [pid for pid, g in guesses.items() if g != majority]

        if not imposters:
            print("Everyone guessed the same! No imposter this round. Try again.")
            continue

        for imp in imposters:
            print(f"\n {players[imp]} is the IMPOSTER! (guessed {guesses[imp]} while others guessed {majority})")
            del players[imp]

        round_num += 1
        max_number -= 1

    print(f"\n{'='*40}")
    print("  FINAL ROUND — Only 2 players left!")
    print(f"  Players: {', '.join(players.values())}")
    print("  A mysterious Player 5 joins...")
    print(f"  Guess either 1 or 2. The ODD ONE OUT loses!")
    print(f"{'='*40}")

    guesses = {}
    while True:
        try:
            g = int(input("Your guess (1 or 2): "))
            if g in [1, 2]:
                guesses[1] = g
                break
            else:
                print("Please guess 1 or 2.")
        except ValueError:
            print("Invalid input.")

    other_pid = [p for p in players if p != 1][0]
    guesses[other_pid] = random.randint(1, 2)
    guesses[5] = random.randint(1, 2)

    print(f"\n{players[other_pid]} guessed: {guesses[other_pid]}")
    print(f"Player 5 guessed: {guesses[5]}")
    print(f"You guessed: {guesses[1]}")

    from collections import Counter
    counts = Counter(guesses.values())
    majority = counts.most_common(1)[0][0]
    loser_guess = [k for k, v in counts.items() if v == 1]

    if not loser_guess:
        print("\n It's a tie! No winner this round.")
    else:
        odd_guess = loser_guess[0]
        if guesses[1] == odd_guess:
            print("\n You are the IMPOSTER! You lose!")
        elif guesses[other_pid] == odd_guess:
            print(f"\n {players[other_pid]} is the imposter! YOU WIN!")
        else:
            print("\n Player 5 is the imposter! YOU and your ally WIN!")

play_game()