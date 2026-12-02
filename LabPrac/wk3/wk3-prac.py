if "log" in "logbook" or "book" in "logbook":
    print ("Word found")
else: 
    print("word not found")

roomTemp = 17
if roomTemp < 16:
    print("The room is too cold")
    print("Blue")
elif roomTemp >= 16 and roomTemp < 20:
    print("The room is a bit chilly") #i KNOW the lecture slides say "room temp is ideal but 16-20 is too cold!!!!"
    print("Green")
elif roomTemp >= 20 and roomTemp < 24:
    print("The room is ideal")
    print("Yellow")
else:
    print("The room is too warm")
    print("Red")