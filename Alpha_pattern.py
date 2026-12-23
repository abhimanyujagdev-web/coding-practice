def alpha_pattern():

    number = int(input("choose a number(the most is 27) "))

    for i in range(1, number):
        for j in range(97, 97 + i):
            print(chr(j), end=" ")
        print()



def pattern():

    number = int(input("choose a number "))

    for i in range(number):
        print(chr(65 + i), end = " ")
        
pattern()
# 65 = A 97 = a, 90 = Z 122 = z
