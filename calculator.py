num1 = int(input('Enter your first number: '))
num2 = int(input('Enter your secound number: '))
op = input('Enter your op (+,-,/,*)')
if op == '+':
    print(num1 + num2)
elif op == '-':
    print(num1 - num2)
elif op == '/':
    print(num1 / num2)
elif op == '*':
    print(num1 * num2)
else:
    print('Invalid opertaion')