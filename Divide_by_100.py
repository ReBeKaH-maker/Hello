try:
 user_input = int(input("Enter a number to divide by 100:"))
 print( 100 / user_input )
except ValueError:
 print("Enter a number next time.")
except ZeroDivisionError:
 print("You cannot divide by zero")