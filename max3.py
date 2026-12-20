import sys

def max3(a,b,c):
    if a>b and a>c:
        return a
    elif b>c:
        return b
    else:
        return c

a=int(sys.argv[1])
b=int(sys.argv[2])
c=int(sys.argv[3])
max = max3(a,b,c)
print("The maximum number is ",max)