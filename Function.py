# FUNCTION 
# A function is a block of code which only runs when it is called. You can pass data, known as parameters, into a function. A function can return data as a result.

# Creating a Function
def greetings_func(name, age):
    print("Hello, "+name+". Welcome to Python Programming. You are "+str(age)+" years old")
    

name = input("Enter your name: ")
age = int(input("Enter your age: "))
greetings_func(name, age)

