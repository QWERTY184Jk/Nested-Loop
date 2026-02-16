#take two input from user
upper = int(input("Please enter a upper range: "))
lower = int(input("Please enter a lower range: "))

print("Prime numbers between", lower, "and", upper, "are: ")
#literate loop from lower limit to upper limit
for num in range(lower,upper + 1):
    #all prime numbers limit to upper limit
    if num > 1:
        for i in range(2, num):
            if (num % i) == 0:
                break
        else:
            print(num)