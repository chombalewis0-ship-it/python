# functions- is a self contained, named block of organized,       reusable code that performs a specific tasks and only runs when it is called.
# Uses include:
# 1. promoting code reusability, 
# 2. simplyfying dubugging and maintance, 
# 3. enhancing code readability and organization.

def greet():
    print("Hi")
    print("Good Morning")
    print("Welcome to Modcom")
    print(" I am a fullstack developer")
greet()  

# function to add to number
def add():
    num1=80
    num2=20
    sum=num1+num2
    print("The sum is",sum)
add()    

def subtract():
    num3=100
    num4=150
    difference=num4-num3
    print("The difference is",difference)

subtract()   

def multiply():
    num5=12
    num6=6
    multiply=num5*num6
    print("The multiplication is",multiply)
multiply()

def divide():
    num7=60
    num8=12
    divide=num8/num7
    print("The division is",divide)
divide()  

def modulus():
    num9=15
    num10=5
    modulus=num9%num10
    print("The modulus is",modulus)
modulus()

def floordivision():
    num11=2100
    num12=7
    floordivision=num11//num12
    print("The floordivision is",floordivision)
floordivision()

def simpleinterest():
    rate=5
    principal=20000
    years=3
    interest=principal*rate*years/100
    print("The simpleinterest is",interest)
simpleinterest()    

def area_square():
    side1=12
    side2=12
    area=side1*side2
    print("The area of a square is",area)
area_square()    

def area_triangle():
    side3=12
    side4=6
    area=side3*side4/2
    print("The area of triangle is",area)
area_triangle()  

def area_circle():
    radius=7
    area=22/7*radius**2
    print("The area of a circle is",area)
area_circle()    


