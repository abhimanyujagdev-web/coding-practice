def square():
    number = int(input("choose a number (it can only be a whole number) "))
    for i in range(number):
        print("1", end = " ")
    print(" ")
        
    for i in range(1, number -1):
        print("1", end = " ")
        for x in range(2, number):
            print(" ", end = " ")
        print("1", end = " ")
        print(" ")
        
    for i in range(number):
        print("1", end = " ")     

square()
