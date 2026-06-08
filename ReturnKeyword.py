def return_func():
    return "Hello, I am a return function. I will return this string when called."

print(return_func())


def add_func(num1, num2):
    print("The sum of "+str(num1)+" and "+str(num2)+" is: ")
    return num1 + num2

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print(add_func(num1, num2))