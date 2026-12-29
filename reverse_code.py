def rev():
    words = str(input("type something "))

    for i in range(len(words) - 1, -1, - 1):
        print(words[i], end = "")
        

rev()
