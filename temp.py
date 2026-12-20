import sys
celsius = float(sys.argv[1])
farenheit = (9*celsius/5)  + 32
print(f"The temperature is {farenheit:.2f} degrees Fahrenheit.")