# function with parameters
def greet(name):
    print("Hi",name)
    print("Good Morning",name)
    print("Hi",name,"welcome to Modcom")

greet("Lewis")    
greet("Chris")


def add(num1,num2):
    sum=num1+num2
    print("The sum is",sum)

add(num1=20,num2=30)    
add(num1=70,num2=30)
add(num1=50,num2=70)


def subtract(num1,num2):
    subtraction=num1-num2
    print("The difference is",subtraction)

subtract(num1=100,num2=40) 

def multiply(num1,num2):
    multiply=num1*num2
    print("The multiple is",multiply)

multiply(num1=34,num2=3) 

def divide(num1,num2):
    divide=num1/num2
    print("The division is",divide)
divide(num1=100,num2=50)  

def modulus(num9,num10):
    modulus=num9%num10
    print("The modulus is",modulus)
modulus(num9=15,num10=5)

def floordivision(num11,num12):
    floordivision=num11//num12
    print("The floordivision is",floordivision)
floordivision( num11=2100,num12=7)

def simpleinterest(rate,principle,years):
    interest=principle*rate*years/100
    print("The simpleinterest is",interest)
simpleinterest(rate=5,principle=20000,years=3,)



def area_square(side1,side2):
    area=side1*side2
    print("The area of a square is",area)
area_square(side1=12,side2=6)    

def area_triangle(side3,side4):
    area=side3*side4
    print("The area of triangle is",area)
area_triangle(  side3=12,side4=6)  

def area_circle(radius):
    area=22/7*radius**2
    print("The area of a circle is",area)
area_circle(radius=7) 

def BMI(height,weight):
    BMI=weight/height**2
    print("The body mass index is",BMI)

BMI(weight=58,height=1)    
    


