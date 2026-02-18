
while True:   

    decimal = int(input("Enter a decimal number: "))
    binary = ""
    num = decimal

    while num > 0:   
        remainder = num % 2
        binary = str(remainder) + binary
        num = num // 2

    print("Binary equivalent of", decimal, "is:", binary)

    choice = input("Do you want to convert another number? (yes/no): ")
    if choice.lower() != "yes":
        break
