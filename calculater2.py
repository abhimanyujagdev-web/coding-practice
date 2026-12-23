print("this a calculater ")
print("you have to insert two numbers and a symbol and then i will calculate it")

number1 = int(input(" choose the first number "))
number2 = int(input(" choose the second number"))          

symbol = str(input("choose an operation, * (which is multiplication), / (which is division), + (which is addition), - (which is subtraction) "))

if symbol == "*":
    print("the answer of", number1,"times", number2,"is",number1 * number2 )

elif symbol == "/":
    if number2 == 0:
        print("you cant divide a number by zero it is infinite")
    else:
        print("the answer of", number1,"divided by ", number2,"is",number1 / number2 )

elif symbol == "+":
    print("the answer of", number1,"plus ", number2,"is",number1 + number2 )

elif symbol == "-":
    print("the answer of", number1,"minus ", number2,"is",number1 - number2 )

else:
    print("this operation is wrong")

