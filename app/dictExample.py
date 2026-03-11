person={
'name':'Edward',
'age':30,
'city':'New York'

}
print("Person details:",person)
#retrieve the city
city=person['city']
print("Person lives in ",city)
#update the name
person['name']='Sakthi'
print("Updated Details of the person",person)

#add a new key-value pair
person['Department']='RND'
print(person)