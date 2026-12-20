def vowelCount(string):
    count = 0

    for i in range(len(string)):
        if (string[i] == 'a' or string[i] == 'A' or string[i] == 'e' or string[i] == 'E' or string[i] == 'i' or string[i] == 'I' or string[i] == 'o' or string[i] == 'O' or string[i] == 'u' or string[i] == 'U'):
            count += 1

    print("Number of vowels in \'{}\' is {}".format(string, count))

string= input("Enter a string: ")

vowelCount(string)
