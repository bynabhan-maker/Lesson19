import random
playing = True
number = str(random.randint(0,9))

print("I will generate a random number between 0 to 9, and you will have to guess the number.")
print("The game ends when you guess the correct number.")
while playing:
    guess = input("Give me your guess: ")
    if number == guess:
        print("You win the game!")
        print("The number was",number)
        break
    else:
        print("Your guess is wrong, try again.")