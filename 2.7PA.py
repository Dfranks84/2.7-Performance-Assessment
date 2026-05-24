# Dennis Franks Jr
# 05/23/2026
# This program allows the user to guess a number and demonstrates
# the use of if/else statements, while loops, and for loops.

studentId = "DENFRA3760"
correctNumber = 5
guessCount = 0

print(studentId)

userName = input("What is your name? ")
userStudentId = input("What is your student ID? ")

while True:
    guess = int(input("Please guess a number between 1 and 10..."))
    guessCount += 1

    if guess < correctNumber:
        print("You guessed too low")

    elif guess > correctNumber:
        print("You guessed too high")

    else:
        print(f"Congratulations, {userName}! You guessed the number in {guessCount} tries!")
        break

print("\nOutput from the 'while' loop:")

counter = 1
while counter <= 5:
    print(f"{correctNumber} incremented by {counter} is {correctNumber + counter}")
    counter += 1

print("\nOutput from the 'for' loop:")

for counter in range(1, 6):
    print(f"{correctNumber} incremented by {counter} is {correctNumber + counter}")
