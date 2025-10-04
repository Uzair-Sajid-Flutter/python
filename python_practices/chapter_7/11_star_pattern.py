n = int(input("Enter your number: "))

for i in range (1, n+1):
    print(" " *(n-i), end="")
    print("*" *(2*i-1), end="")
    print("")

for i in range (1, n+1):
    print("*" *(n+2-i), end="")
    print(" " *(n-1), end="")
    print("")