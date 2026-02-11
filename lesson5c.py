def age():
    age=18

    if age>=18:
        print("You can vote")

    else:
        ("You are underage")  
age()


def even():

    for num in range(20,51,2):
         if num%2==0:
             print("The number is even",num)
   
even()

def number():
    number=float(input("Enter number: "))

    if number % 3==0 and number % 5==0:
        print("Fizzbuzz")
    elif number % 3==0:
        print("Fizz")
    elif number %5==0:
        print("Buzz")

    else:
        print("The number")
number()            










