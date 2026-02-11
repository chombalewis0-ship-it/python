
income=float(input("Enter income: "))
if  income <=5999:
    print("contribution:150")

elif income >=6000 and income <=7999:
    print("contribution:300")

elif income >=8000 and income <=11999:
    print("contribution:400")

elif income >=12000 and income <=14999:
    print("contribution:500")

elif income >=15000 and income <=19999:
    print("contribution:600")

elif income >=20000 and income <=24999:
    print("contribution:750")

elif income >=25000 and income <=29999:
    print("contribution:850")

elif income >=30000 and income <=49999:
    print("contribution:1000")   

elif income >=50000 and income <=99999:
    print("contribution:1500")

elif income >=100000:
    print("contribution:2000")    


else:
    print("Did not contribute")    

