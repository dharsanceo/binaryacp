num = int(input("Enter a decimal number: "))
binary = ""
for i in range(1):
    n = num
    while n > 0:
        binary = str(n % 2) + binary
        n = n // 2
print("Binary number:", binary)

