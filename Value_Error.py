try:
 user_input = int(input("Enter a number:"))
 print(user_input)
except ValueError:
 print("Please enter a number next time.")