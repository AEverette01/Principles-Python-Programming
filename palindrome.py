import sys

def checkPalindrome(string):
    lowercase = string.lower()

    palindrome = True

    i = 0

    j = len(lowercase) - 1

    while (i <= j):
        if (not((lowercase[i] >= 'a' and lowercase[i] <= 'z') or (lowercase[i] >= '0' and lowercase[i] <= '9'))):
            i += 1

        elif (not((lowercase[j] >= 'a' and lowercase[j] <= 'z') or (lowercase[j] >= '0' and lowercase[j] <= '9'))):
            j -= 1

        elif (lowercase[i] == lowercase[j]):
            i += 1
            j -= 1

        else:
            palindrome = False
            break

    if (palindrome == True):
        print("It's a palindrome!")

    else:
        print("It's not a palindrome!")

string = sys.argv[1]

checkPalindrome(string)
