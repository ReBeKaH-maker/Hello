
int(input("Enter your age:"))
try:
 if age % 2 == 0:
     print("Your age is even.")
 else:
     print("Your age is odd.")
except ValueError:
   print("Please enter a valid number.")
finally:
   print("Bye! Thank you for visiting!")