n = int(input("what is the size of the array? "))

arr = [0]*n

for i in range(len(arr)):   #len is asking the size of the array = n
    arr[i] = int(input(f"assign the number {i} "))

#arr[0] = first box, arr[1]= second box, .............., arr[n - 1] = last box
#arr = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, ............]
#  i =  0, 1, 2, 3, 4, 5, 6, 7, 8, 9, ...............
for i in range(n):
    print(arr[i])
    
