import random

number_to_guess = random.randint(1,100)
while True:

    #try and except are used when we want to handle errors gracefully, if we write the a in the int place the system will crash out so we use try and except to handle error.
    try:

     guess = int(input("Guess the number between 1 to 100: "))
     if guess<number_to_guess:
         print("Too Low")
     elif guess> number_to_guess:
         print("Too High")
     else:
         print("BINGO You Guessed it right!!")

    except ValueError:
        print("Invalid input! Please enter a number between 1 and 100.")