def average(mark1, mark2, mark3):
    return (mark1 + mark2 + mark3) / 3
SMark1 = int(input('What is mark 1? '))
SMark2 = int(input('What is mark 2? '))
SMark3 = int(input('What is mark 3? '))
answer = average(SMark1, SMark2, SMark3)
print(f'The average is {answer}')