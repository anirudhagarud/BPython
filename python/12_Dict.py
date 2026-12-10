'''
Dictionary =  in Python is a built-in data structure that stores data in key-value pairs.
'''

jayesh_details = {'name':'Jayesh' ,'Age' : 24,'City' : 'Pune'}
print(type(jayesh_details))     #<class 'dict'>

#Create a dict with state with capitals
state = {'Maharashtra':'Mumbai','Gugrat':'Gandhi Nagar','Madhya Pradesh':'Bhopal','Uttar Pradesh':'Lakhnau','Karnataka':'Bangloor','Telangana':'Hydrabad'}
print(type(state))
print(state)

#Crate a dict with 3 programming language with who crearted
progrLan = {'Python':'Guido van Rossum','Java':'James Gosling','C++':'Bjarne Stroustrup','C':'Dennis Ritchie','R':'Ross Ihaka and Robert Gentleman'}
print(progrLan)

'''
Key : Immutable (int,float,str,tuple) and unique
'''
square = {1:1,2:4,3:9,4:16}
print(type(square))
print(square)

chapter = {1.1:"Introduction about Python",1.2:"Class and object",1.3:"Methods and attributes"}
print(chapter)

result = {"Kunal yadav":"Pass","Rajes":"Fail"}
print(result)


#Use multiple data type in dict
student = {"Roll":23,"Name":"Panav","Persentage": 89.78,"Marks":{"Python":78,"Java":67,"c":61},"Coruses":["da","ds","Ml"]}
print(student)

