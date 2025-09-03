def add (P,Q):
    return P + Q
def subtract (P,Q):
    return P - Q
def multiply (P,Q):
    return P * Q
def divide (P,Q):
    return P / Q

print("Please select the operation: a for add,b for subtract ,c for multiply ,d for divide.")
choice = input ()
num1 = int(input("Please enter the first number:"))
num2 = int(input("Please enter the second number:"))

if choice == "a":
    print(add(num1,num2))
elif choice == "b":
    print(subtract(num1,num2))
elif choice == "c":
    print(multiply(num1,num2))
elif choice == "d":
    print(divide(num1,num2))
else:
    print("This is an invalid input!")
    
