User_Input = input('Enter a word or sentence: ')
count = 0
for letter in User_Input:
    if letter in 'aeiou' :
        print('vowel found')
        count += 1
if count == 0:
    print('No vowels found')
print(f'The count is {count}')