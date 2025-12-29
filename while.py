# i=1
# while i<=5:
#     print(i)
#     i+=1



# i=7
# while i>0:
#     print(i)
#     i-=1



# name = ""
# while name != "prashant":
#     name = input("enter your name: ")

import sys
def add():
    a = int(input("enter 1st value: "))
    b = int(input("enter 2nd value: "))
    print("Add= ", a+b)

def sub():
    a = int(input("enter 1st value: "))
    b = int(input("enter 2nd value: "))
    print("Sub= ", a-b)

def div():
    a = int(input("enter 1st value: "))
    b = int(input("enter 2nd value: "))
    print("div= ", a/b)

def mul():
    a = int(input("enter 1st value: "))
    b = int(input("enter 2nd value: "))
    print("mul= ", a*b)

while True:
    print("1. Addition ")
    print("2. Subtraction ")
    print("3. Division ")
    print("4. Multiplication ")
    print("5. Exit ")

    choice = int(input("enter your choice: "))
    if choice == 1:
        add()
    elif choice == 2:
        sub()
    elif choice == 3:
        mul()
    elif choice == 4:
        div()
    elif choice == 5:
        sys.exit()