import sys

if len(sys.argv) != 3:
    print("Usage: python melson.py <num1> <num2>")
    sys.exit(1)

num1 = int(sys.argv[1])
num2 = int(sys.argv[2])

print("Number 1:", num1)
print("Number 2:", num2)
print("Sum:", num1 + num2)