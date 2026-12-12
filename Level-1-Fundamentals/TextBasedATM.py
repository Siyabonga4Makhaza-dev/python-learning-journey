print('==== WELCOME TO THE MAKHAZA ATM ====')
print('')
balance = 5875

while True:
    print('1. Check balance')
    print('2. Deposit money')
    print('3. Withdraw money')
    print('4. Exit')
    choice = int(input('Pick your option'))
    if choice == 1:
         print(f'Here is your balance: {balance}')

    elif choice == 2:
        # deposit_amount = int(input('Enter the amount you want to deposit: '))
        # balance = deposit_amount + balance
        # print(f'Successful! Here is your new balance: {balance}')
        print('Enter your cash notes into to the open slot below')
        print('Successful! your money has been deposited.')

    elif choice == 3:
        withdrawal_amount = int(input('Enter the amount that you want to withdraw: '))
        if withdrawal_amount <= 0:
            print(f'Error! withdrawal amount cannot be zero or less than zero, this is your balance {balance}')
        
        elif withdrawal_amount <= balance:
            balance = balance - withdrawal_amount
            print(f'Successful! here is the remaining balance: {balance}')
        
        elif withdrawal_amount > balance:
            print(f'Error! you cannot withdraw more than what you have, this is your balance {balance}')

    elif choice == 4:
        print('Goodbye thank you for using our service.')
        break

    else:
        print('Invalid selection please choose an option from 1 to 4.')
