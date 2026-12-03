number = 31
user_input = int(input("I am thinking of a number from 1 to 50 guess the number:"))
lives = 5
while user_input != number and lives > 0:
 if lives == 0:
    print("YOU LOSE! the number was:",number)
    break
 elif user_input == number:
    print("YOU WIN! the is:",number)
    break
 elif user_input > 50:
    print("HOT! Your over 50!")
    lives = lives - 2
    user_input = int(input("Try again:"))
 elif user_input < 1:
    print("ICE COLD! Your under 1!")
    lives = lives - 2
    user_input = int(input("Try again:"))
 elif user_input > number:
    print("Warm! it's a bit lower than that!")
    lives = lives - 1
    user_input = int(input("Try again:"))
 elif user_input > number:
    print("Cold! it's a bit higher than that!")
    lives = lives - 1
    user_input = int(input("Try again:"))
 else:
    user_input = int(input("Error Try again:"))