def Divbile_by_3(n):
    if n % 3 == 0:
        return True
    else:
        return False
def cube(n):
    if Divbile_by_3(n):
        print(n,"cubed is",n ** 3)
    else:
        print("The number is not divisible by 3")

number = int(input("Enter a number:"))
cube(number)