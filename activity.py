def hello():
    print("Hello, world!")

hello()

def introduction(name):
    print(f"My name is ",name)

introduction("Alice")

def my_introduction(name):
    print("My name is ",name)

name=input("Enter your name ")
my_introduction(name)

def add(num1, num2):
    print("The sum is ", num1 + num2)
    return sum

num1 = int(input("Enter first number "))
num2 = int(input("Enter second number "))
add(num1, num2)

def recur_factorial(n):
    if (n==1):
        return 1
    else:
        return n * recur_factorial(n-1)

n=int(input("Enter a number to find factorial "))
print("The factorial of ",n,"is",recur_factorial(n))

def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    return x / y

x=int(input("Enter first number "))
y=int(input("Enter second number "))
print("Addition of the numbers is ",add(x,y))
print("Subtraction of the numbers is ",subtract(x,y))
print("Multiplication of the numbers is ",multiply(x,y))
print("Division of the numbers is ",divide(x,y))