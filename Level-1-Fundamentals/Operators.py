Number_1 = int(input('Enter the first numerical value '))
Number_2 = int(input('Enter the second numerical value '))

Sum = Number_1 + Number_2

if Number_1 >= Number_2 :
    Difference = Number_1 - Number_2
elif Number_1 <= Number_2 :
    Difference = Number_2 - Number_1

Product = Number_1 * Number_2

Quotient = Number_1 / Number_2

Remainder = Number_1 % Number_2

print(f'Sum = {Sum}')
print(f'Difference = {Difference}')
print(f'Product = {Product}')
print(f'Quotient = {Quotient}')
print(f'Remainder = {Remainder}')
