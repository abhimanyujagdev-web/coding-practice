def diamond():
    number = int(input("choose a number(it can only be a whole number) "))

    for k in range(1, number - 1):
        for x in range(number - k):
            print(" ", end=" ")
        for x in range(k -1):
            print("*", end = " ")
        for x in range(k):
            print("*", end=" ")
        print(" ")

        
    for k in range( number - 1, 0, -1):
        for x in range(number - k, 0 , -1):
            print(" ", end=" ")
        for x in range(k -1, 0, -1):
            print("*", end = " ")
        for x in range(k, 0, -1):
            print("*", end=" ")
        print(" ")


diamond()

def equi_triangle():
    number = int(input("choose a number(it can only be a whole number) "))

    for k in range(1, number + 1):
        for x in range(number - k):
            print(" ", end=" ")
        for x in range(k - 1):
            print("*", end = " ")
        for x in range(k):
            print("*", end=" ")
        print(" ")

equi_triangle()


#for square
def square():
    number = int(input("choose a number (it can only be a whole number) "))
    for i in range(number):
        for x in range(number):
            print("*", end = " ")
        print(" ")  
print("hello i will give you four shapes to make with stars, here is the first one") 
print("  ")
square()
#for triangle
def R_triangle():    
    number = int(input("choose a number (it can only be a whole number) "))
    for i in range(1,number, +1):
        for x in range(i):
            print("*", end = " ")
        print(" ")

print("hello i will give you four shapes to make with stars, here is the second one") 
print("  ")
R_triangle()
#for rectangle
def rectangle():
    number1 = int(input("choose the length "))
    number2 = int(input("choose the breadth "))
    for i in range(number1):
        for x in range(number2):
            print("*", end = " ")
        print(" ")
    print("there are",number1 * number2,"stars")
print("hello i will give you four shapes to make with stars, here is the third one") 
print("  ")
rectangle()
#for opposite triangle
def opp_triangle():
    number = int(input("choose a number(it can only be a whole number) "))
    for i in range(number, 0, -1):
        for x in range(i):
            print("*", end = " ")
        print(" ")

print("hello i will give you four shapes to make with stars, here is the last one") 
print("  ")

opp_triangle()







































