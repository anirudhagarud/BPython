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

product_detail = {"P_id":[101,102,103],"P_name":{"Laptop":101,"Mobile":102,"Tab":103},"P_Price":{"Laptop":50000,"Mobile":2000,"Tab":38000}}
print(product_detail)


'''
Values ---> mutable or imutable and Duplicate
'''
course_details = {'coursename':'Data Analystics','Duration':'5 months','Fees':45000}
print(course_details)
print(type(course_details))

'''
syntax = var[key] = value

#using method

vr.update(key = value)
'''

course_details['trainer'] = 'Vaibhav Patil'
course_details['batch_no'] = 1348
course_details.update(discount = 20)
print(course_details)

'''
How to acces dat?

sytnax = var[key]

method = 
 
var.get[key]
'''

fees = course_details['Fees']
print(fees)

duration = course_details.get('Duration')
print(duration)

#For delting element use pop
course_details.pop('Duration')
print(course_details)

print(course_details.popitem())     #It gives Key an Value both...
print(course_details)

'''
How to update

var[key = value]
'''

course_details['coursename'] = 'Data Science'
course_details['duration'] = '6 months'
print(course_details)

'''
How to add?
    var[key] = value
How to access?
    var[key]
How to delete?
    var.pop(key)
How to Update?
    var[key] = value
'''

'''
create product ----> Product_Id,name,category,mrp
and check datetype
'''

Product = {'Product_ID' : 101,'Product_Name':'Laptop','Category':'Electornics','Mrp':50000}
print(type(Product))

#Add Discount_Persentage
discount = Product['Discount_Persentage'] = 20
print(discount)

#Access category
print(Product['Category'])

#Access MRP
print(Product['Mrp'])

#Mrp Update
Product['Mrp'] = 60000
print(Product)

#Delete Product ID
Product.pop('Product_ID')
print(Product)

#For See Keys
print(Product.keys())
#For See Values
print(Product.values())
#For See Items
print(Product.items())

#fromkeys = Is a dictionary class method that creates a new dictionary from an iterable of keys, assigning a single default value to all of them
student = ['Nikhil','Pramod','Krishna']
print(dict.fromkeys(student,0))

print()

#For key
Product = {'Product_ID' : 101,'Product_Name':'Laptop','Category':'Electornics','Mrp':50000}
for i in Product:
    print(i)


print()

#For value 
Product = {'Product_ID' : 101,'Product_Name':'Laptop','Category':'Electornics','Mrp':50000}
for i in Product.values():
    print(i)

print()

#For both we use (item)
Product = {'Product_ID' : 101,'Product_Name':'Laptop','Category':'Electornics','Mrp':50000}
for i in Product.items():
    print(i)

print()
#But item give both value in tuple then we give two varaible
#For both we use (item)
Product = {'Product_ID' : 101,'Product_Name':'Laptop','Category':'Electornics','Mrp':50000}
for i,j in Product.items():
    print(i,j)