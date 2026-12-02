password = input("Enter your password, one by one: ")

if len(password) < 5:
    print("Your password is too short. Please enter a password that is at least 5 characters long.")
    password = input("Enter your password, one by one: ")

print("You have entered the password: ", password)

while (password != "FRAME"):
    print("While " + password + " is a great password, it's not the right one. Try again.")
    password = input("Enter the passcode: ")


print("Initialising self destruct sequence...")
print("3...")
print("2...")
print("1...")
print("Just kidding. ")
print("You've entered the correct code, FRAME. Welcome to the secret club.")