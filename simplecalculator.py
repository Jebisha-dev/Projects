# a=float(input("Enter the value of a:"))
# b=float(input("Enter the value of b:"))
# choice=int(input("Enter your choice:"))
# if choice ==1:
#     print(a+b)
# elif choice==2:
#     print(a-b)
# elif choice==3:
#     if b>=0:
#         print(a/b)
#     else:
#         print("Cannot divided by zero ")
# elif choice==4:
#     print(a*b)
# else:
#     print("Invalid")

# using functions and loops

a=float(input("Enter the value of a:"))
b=float(input("Enter the value of b:"))


def addition(a,b):
    return a+b
def subtraction(a,b):
    return a-b
def multiplication(a,b):
    return a*b
def Division(a,b):
    if b!=0:
        return a/b
    else: 
        print("cannot divided by zero")
while True:
    print("\n Simple Calculator")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Exit")

    choice=int(input("Enter your choice:"))

    if choice ==1:
        addition(a,b)
    elif choice == 2:
        subtraction(a,b)
    elif choice == 3:
        multiplication(a,b)
    elif choice == 4:
        Division(a,b)
    elif choice == 5:
        break
    else:
        print("Invalid")






