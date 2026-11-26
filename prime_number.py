number = int(input("Enter a number:"))
i = 2
number_prime = True
while i<number:
    if number%i == 0:
        number_prime = False
        break
    i += 1
if number_prime == True:
    print(number,"is a prime number")
else:
    print(number,"is not a prime number")
