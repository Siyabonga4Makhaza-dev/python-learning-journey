Number1 = int(input('First number: '))
Number2 = int(input('Second number: '))

def add(Number1, Number2):
    return Number1 + Number2

def subraction(Number, Number2):
    return Number1 - Number2

def multiplication(Number1, Number2):
    return Number1 * Number2

def devision(Number1, Number2):
    return Number1 / Number2

operation = input('Choose an operation (+, -, *, /): ')
if operation == '+' :
    result = add(Number1, Number2)
    print(result)

elif operation == '-' :
    result = subraction(Number1, Number2)
    print(result)

elif multiplication == '*' :
    result = multiplication(Number1, Number2)
    print(result)

elif devision == '/' :
    result = devision(Number1, Number2)
    print(result)

else:
    print('Invalid input for the operation!')

