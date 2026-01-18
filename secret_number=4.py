secret_number=4
attempt=1
print("Guess the number from 1 to 10")
while (attempt<=3):
    guess=int(input(f"Attempt {attempt}/3 : Enter the Guess number: "))
    if (guess==secret_number):
        print("You Guessed it correct.")
        break
    elif (guess>secret_number):
        print("Incorrect.The number is lower")
    else:
        print("Incorrect.The number is higher")
    attempt=attempt+1
    if attempt>3:
        print("Maximum Attempt.The correct number is 4")