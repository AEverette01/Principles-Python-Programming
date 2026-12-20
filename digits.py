def countDigits(num):
    count = 0

    for i in range(len(num)):
        if (num[i] != '.'):
            count += 1

    print("Number of digits in \'{}\' is {}".format(num, count))

num = input("Enter a number: ")

countDigits(num)
