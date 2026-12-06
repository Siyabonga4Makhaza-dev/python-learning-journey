Test_Mark = int(input('What is your test mark? '))
if Test_Mark < 0 or Test_Mark > 100:
    print('Invalid mark')
elif Test_Mark <= 49:
    print('fail')
elif Test_Mark >= 75:
    print('distinction')
else :
    print('pass')