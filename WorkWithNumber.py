user_input = int(input('Please enter your number:'))
if 9999>=user_input>=1000:
        number1,first = divmod(user_input,10)
        number1,second = divmod(number1,10)
        number1,theer = divmod(number1,10)
        number1, four = divmod(number1, 10)
else:
    print('You enter wrong number')
print(first)
print(second)
print(theer)
print(four)
