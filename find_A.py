user = input("Enter a word:")
for i in user:
    if i == "A" or i == "a":
        print("Found the letter A")
        break
    else:
        continue