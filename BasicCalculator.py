x = int(input('Enter First Number: '))
y = int(input('Enter Second Number: '))

ope = input('Enter operator: ')


if ope == '+':
    print('Sum is: ',x + y)
    
elif ope == '-':
    print('Sub is: ',x - y)
    
elif ope == '*':
    print('Mul is: ',x * y)
    
elif ope == '/':
    print('Div is: ',x / y)
    
elif ope == '%':
    print('Mod is: ',x % y)
    
else:
    print('Invalid Operator')