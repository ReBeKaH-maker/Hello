word = input("Enter a word:")
char = input("Enter a char to find:")
count = 0 
for i in word:
    if i == char:
        count = count + 1
print("The are",count,char,"'s in  the word",word)