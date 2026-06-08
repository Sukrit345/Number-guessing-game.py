random = int(input("Enter a number between 1 and 50: "))
lives = 5 
while lives > 0:
    guess = int(input("Enter your guess: "))
    if guess == random:
        print("Congratulations! You guessed the number.")
        break
    elif guess < random:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    lives -= 1

if lives == 0:
    print(f"Game over! The number was {random}.")