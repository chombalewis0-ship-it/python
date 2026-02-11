# logical operators

# marks=12

marks=float(input("Enter student marks: "))
if marks >=0 and marks <=20:
    print("Failed")

elif marks >=21 and marks <=40:
    print("Below avarage")

elif marks >=41 and marks <=60:
    print("Above average")

elif marks >=61 and marks <=100:
    print("Execellent")

else:
    print("Invalid marks")    

