degree = 0
minutes = 0
seconds = 0
calc = 0.0

while(True):
    conAsk = input("Do you want to continue entering a number? (y/n) ")
    if (conAsk == "y" or conAsk == "Y"):
        try: 
            degree = int(input("Enter the degree: "))
            minutes = int(input("Enter the minute: "))
            seconds = int(input("Enter the second: "))

            calc = abs(degree) + (minutes/60) + (seconds/3600)
            #if (degree >0): <---- unnecessary code as the absolute value is already being calculated
                #print(degree, chr(176), minutes, chr(180), seconds, chr(180), chr(180), " -->", calc)
            
            print(degree, chr(176), minutes, "ₘ", seconds, "ₛ", " -->", -calc)
        except:
            print("Please enter a valid number.")
    else:
        print("bye bye")
        break
