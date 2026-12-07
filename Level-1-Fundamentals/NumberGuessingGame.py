import random

Secret_Number = random.randint(1, 10)

UserNumber = int(input('I am a number, guess my number (1-10): '))
while UserNumber != Secret_Number:
    if UserNumber > Secret_Number:
        print('Wrong, too high!')
        UserNumber = int(input('I am a number, guess my number (1-10): '))
    elif UserNumber < Secret_Number:
        print('Wrong, too low!')
        UserNumber = int(input('I am a number, guess my number (1-10): '))

print(f'Correct! my number is {Secret_Number}')