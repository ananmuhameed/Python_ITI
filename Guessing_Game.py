import random
def game_loop():
    attempts = 7
    print("""
    Welcome to Number Guessing Game!
    I'm thinking of a number between 1 and 100.
    You have 7 attempts.
    """)
    while True:
        rand_num = random.randint(1,100)
        current=1
        while current <= attempts:
            guess = input(f"Attempt {current} - Your guess: ")
            try:
                guess = int(guess)
            except Exception:
                print("Invalid input")
                continue
            if guess < rand_num:
                print("Too low! Try again.")
            elif guess > rand_num:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You guessed it in {current} attempts!")
                break
            current += 1
        else:
            print("You Failed! No more attempts")
        ans = input("Play again? (yes/no): ").lower()
        if ans == "no":
            print("Thanks for playing!")
            break
game_loop()