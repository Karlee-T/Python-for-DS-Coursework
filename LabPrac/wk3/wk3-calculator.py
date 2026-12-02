while True:
    num1 = input("Enter a number: ")
    if not num1.isdigit():
        print("You've entered something that isn't a number. Try again and enter a number")
        continue
    num2 = input("Enter another number: ")
    if not num2.isdigit():
        print("You've entered something that isn't a number. Try again and enter a number")
        continue
    print("Enter A for addition, S for subtraction, M for multiplication or X to exit the program")
    letter = input("Enter a letter: ").capitalize()
    if letter != "A" and letter != "S" and letter != "M" and letter != "X":
        print("You've entered something that isn't a valid letter. Try again and enter a valid letter")
        continue

    if letter == "A":
        print("The sum of your numbers is: ", int(num1) + int(num2))
    elif letter == "S":
        print("The difference of your numbers is: ", int(num1) - int(num2))
    elif letter =="M":
        print("The product of your numbers is: ", int(num1) * int(num2))
    elif letter == "X":
        print("Bye bye")
        break
