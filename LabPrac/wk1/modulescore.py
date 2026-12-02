#practice 3

print("Welcome to the Deparment of Computer Science and Digital Technologies. ")
print("This program will calculate your mark for a module.")

while True: #a while true loop to keep the program running until the user exits

    moduleName = input ("What module would you like to check your grade for? ")

    while not (moduleName == "CN5021" or moduleName == "CN5000" or moduleName == "CN5005"): #error checking for module name
        print("Please enter a valid module name.")
        moduleName = input ("What module would you like to check your grade for? ")

    while True:
        try: 
            receivedMark = int(input("What mark did you receive? "))
            if 0 <= receivedMark <= 100: #error checking for mark
                break
            print("enter a score between 0 and 100")
        except ValueError:
            print("Please enter a whole number.")


    if receivedMark >= 70:
        grade = "A"
    elif receivedMark >= 60:
        grade = "B"
    elif receivedMark >= 50:
        grade = "C"
    elif receivedMark >= 40:
        grade = "D"
    else:
        grade = "F"

    print(f"Your mark of {receivedMark}% in {moduleName} is a grade {grade}.")

    if grade == "A":
        print("Over 70%. Well done.")
    elif grade == "F":
        print("You have failed this module. Contact your tutor for advice.")

    again = input('\nWould you like to check another module? (y/n): ').lower()
    if again != 'y':
        print("Bye bye.")
        break


    
