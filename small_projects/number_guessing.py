import random

print("This is a number guessing game Computer picks a number and user guess the number")

secret_number= random.randint(0,10)

guess = input("Enter your number between 0 to 10: ")

if secret_number == guess:
    print("Congratulation you guess the number:")
else:
    print("So sad computer win this game!")
    print("Computer pick this number: ", secret_number)