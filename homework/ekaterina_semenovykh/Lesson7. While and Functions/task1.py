a = 25
while True:
    user_input  = int(input('Guess the number! Your number is '))
    if a != user_input:
        print("Try again")
    else:
        print("Congratulations! You guessed it!")
        break
