import sys
def main():
    if len(sys.argv) == 4:
        a = float(sys.argv[1])
        b = float(sys.argv[2])
        c = float(sys.argv[3])
        d = (b ** 2) - (4 * a * c)
    
        if d < 0 or a == 0:
            print("There are no roots")
        else:
            root1 = (-b + d ** 0.5) / (2 * a)
            root2 = (-b - d ** 0.5) / (2 * a)
            print("The solutions are {:0.2f} and {:0.2f}".format(root1,root2))
    else:
        print("Please provide 3 numbers as command line arguments")
main()