import sys

if len(sys.argv) == 2:
    celsius = float(sys.argv[1])
else:
    print("No input given - using default value.")
    celsius = 0

fahrenheit = (celsius * 9 / 5) + 32

print("Temperature in Celsius   :", celsius)
print("Temperature in Fahrenheit:", fahrenheit)
print("Final Temperature Conversion Completed")