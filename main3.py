#Calculator

def add (n1,n2):
    return n1 + n2
def subtract (n1,n2):
    return n1 - n2
def multiply (n1,n2):
    return n1 * n2
def divide (n1,n2):
    return n1 / n2

print("Choose an option:")
print("a) Addition")
print("b) Subtraction")
print("c) Multiplication")
print("d) Division")
choice=str(input("Enter your choice, a, b, c, d:"))
n1=int(input("Enter your number 1:"))
n2=int(input("Enter your number 2:"))

if (choice=="a"):
    print(n1, "+", n2, "=", add(n1, n2))
elif (choice=="b"):
    print(n1, "-", n2, "=", subtract(n1,n2))
elif (choice=="c"):
    print(n1, "*", n2, "=", multiply(n1, n2))
elif (choice=="d"):
    print(n1, "/", n2, "=", divide(n1, n2))
else:
    print("Invalid Input")