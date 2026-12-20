import numpy as np

def arrayOperations(int1, int2, int3, int4):
    total = 0
    
    array = np.array([int1, int2, int3, int4])

    for i in range(len(array)):
        total += array[i]

    print("Type of array: {}".format(type(array)))

    print("Sum of array elements: {}".format(total))

int1 = int(input("Enter the first integer: "))
int2 = int(input("Enter the second integer: "))
int3 = int(input("Enter the third integer: "))
int4 = int(input("Enter the fourth integer: "))

arrayOperations(int1, int2, int3, int4)
