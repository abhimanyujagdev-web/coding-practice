print("this is a calculater")
amount = int(input("how many numbers do you want to calculate with? "))
answer = float(input("choose a number "))
for i in range(amount - 1):
    symbol = str(input("now choose the operation, multiplication = *, division = /,addition = + or subtraction = - "))
    number = float(input("choose the next number "))

    if symbol == "*":
        print("the answer is", answer,"times",number,"is",answer * number)
        answer = answer * number

    elif symbol == "/":
        if number == 0:
            print("error! this is not possible")
        else:
            print("the answer is", answer,"divided by", number,"is", answer / number)
            answer = answer / number

    elif symbol == "+":
        print("the answer is", answer ,"plus", number,"is", answer + number)
        answer = answer + number
        
    elif symbol == "-":
        print("the answer is",answer,"minus", number,"is", answer - number)
        answer = answer - number

    else:
        print("this symbol is wrong")

        
