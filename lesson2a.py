# Alist is mutable and it is represented by square brackets[]

cars=["Honda","Surf","Mazda","BMW","Subaru","Ferrari","Toyota"]
print(cars)

# accessing single item in the list

print(cars[2])
print(cars[6])
print(cars[4])
print(cars[3])

# slicing

print(cars[1:4])
print(cars[4:7])
print(cars[2:6])
print(cars[1:])
print(cars[3:])

# adding an item to a list

cars.append("Range Rover")
print(cars)

cars.append("Mercedes")
print(cars)

# inserting item in a list
cars.insert(2,"Nissan")
print(cars)
cars.insert(4,"Dodge")
print(cars)