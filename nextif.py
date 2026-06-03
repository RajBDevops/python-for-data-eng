

print("please enter the details")
Pvalue = int(input ("please enter the Pvalue " ))
Gen = input("please enter the gender M/F, ")
CType = input("please enter the new or existing E/N ")

if Gen == 'M' and CType == 'E':
    if Pvalue > 10000:
        Total = Pvalue - (Pvalue*20/100)
        print("final amount is", Total, "and get vochar of rupees 800")
    elif Pvalue > 5000 and Pvalue<=10000:
        Total = Pvalue - (Pvalue*15/100)
        print ("final amount is", Total, "and get vochar of rupees 500")

elif Gen == 'M' and CType == 'N':
    if Pvalue > 10000:
        Total = Pvalue - (Pvalue*20/100) 
        print("final amount is", Total, "and get vochar of rupees 200")

    elif Pvalue > 5000 and Pvalue <= 10000:
        Total = Pvalue - (Pvalue*15/100)
        print ("final amount is", Total, "and get vochar of rupees 100")


elif Gen == 'F' and CType == 'E':
    if Pvalue > 10000:
        Total = Pvalue - (Pvalue*20/100) 
        print("final amount is", Total, "and get vochar of rupees 1500")

    elif Pvalue > 5000 and Pvalue<=10000:
        Total = Pvalue - (Pvalue*15/100)
        print ("final amount is", Total, "and get vochar of rupees 1000")

elif Gen == 'F' and CType == 'N':
    if Pvalue > 10000:
        Total = Pvalue - (Pvalue*20/100) 
        print("final amount is", Total, "and get vochar of rupees 400")

    elif Pvalue > 5000 and Pvalue<=10000:
        Total = Pvalue - (Pvalue*15/100)
        print ("final amount is", Total, "and get vochar of rupees 200")
else:
    print("please enter the correct values")

