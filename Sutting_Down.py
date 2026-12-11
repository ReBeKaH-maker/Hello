def shut_down(value):
    cleaned = value.strip().lower()
    if cleaned == "yes":
        print("Shutting down")
    elif cleaned == "no":
        print("Shutdown aborted")
    else:
        print("Error: enter yes/no")


var = input("Shut down the computer? (yes/no): ")
shut_down(var)