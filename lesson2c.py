# Dictionary
# its a collection of key value pairs

person={
    'first name':'John',
    'last name':'Doe',
    'age':20,
    'salary':5000,
    'favourite color':["Blue","green","red"]
}

print(person)

# updating the dictionary

person['age']=30
print(person)

person['salary']=30000
print(person)

person['favourite color']=["purple","pink","yellow"]
print(person)

person['first name']='Lewis'
print(person)

person['last name']='Chomba'
print(person)

# adding an item in the dictionary

person["passport"]="12deha05"
print(person)

# deleting an item from the list

del person['last name']
del person['first name']

print(person)

del person['salary']
print(person)


person["salary"]=300000
print(person)

person['name']="Lewis Chomba"
print(person)

person['ID NO']=234567809
print(person)

person['hobbies']=["Driving","Hicking","Walking"]
print(person)