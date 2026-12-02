print()
print("Carpet Cost Calculator") #header for formatting
print("The cost of carpet is £12.99 per square metre.") #let user know cost of carpet per square metre
print()
length = float(input("What is the length of the room in meters? "))#storing length in a float variable for decimal values
width = float(input("What is the width of the room in meters? ")) #storing width in a float variable for decimal values

area = length * width
cost = area * 12.99

print() #adding in a blank line for formatting
print("The area of your room is {:.2f} square metres.".format(area))
print("Calculating... {:.2f}sqm times by £12.99 per square metre".format(area)) #extra lines for formatting
print("The total cost of the carpet will be £{:.2f}".format(cost))
print()