#import sys
#print("Please enter old and new units in command line")
#oldUnits = int(sys.argv[1])
#newUnits = int(sys.argv[2])
oldUnits = int(input("please enter old units "))
newUnits = int(input("please enter new units "))
units = newUnits - oldUnits
if units>500:
        result = units *7
        print("total power bill", result)
elif units>400 and units<=500:
        result = units *6
        print("total power bill", result)
elif units>300 and units<=400:
        result = units *4
        print("total power bill", result)
elif units>200 and units<=300:
        result = units *2
        print("total power bill", result)
elif units>100 and units<=200:
        result = units 
        print("total power bill", result)
else:
        print("no bill")