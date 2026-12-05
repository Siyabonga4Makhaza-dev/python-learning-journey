name = str(input('What is your name? '))
Age = int(input(name + ' what is your age? '))
if Age < 18:
    print(name + ' you are a minor')
elif Age >= 18:
    print(name + ' you are an adult')
else:
    print('Invalid input')
