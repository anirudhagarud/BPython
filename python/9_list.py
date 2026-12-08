#list is a "," seperated element 
#list is a hetrogenieus
#list uses a index elemenet
'''commnly we use list, if we need a protected data then we use tuple
,if we need unique and peroformance then use set and 
dict is use when we need to mapping and in key value pair data.
''' 


# # List = mutable , [] , Ordered
# # Tuple = Immutable , () , Ordered
# # Set = Mutable , {} , Unordered
# # dic = Mutable , {Key:value} , Ordered

# #List 
# lst = [1,2,3]
# print(lst)

# lst[0] = 100    #change 0 index
# lst.append(4)   #add 4 in list
# print(lst)

# l = [10,5,7,True,[1,2,3]]           #We can add diff types of data type in the list
# print(l)

# #Task
# district = ['Pune','Nashik','Mumbai','Thane','Nagpur']
# print(district[2])
# print(district[-1])
# print(district[-3])
# print(type(district))
# print(id(district))

numbers = [10,20,[11,22,33,"Kunal",44,55],30,40,50,"Pavan"]
print(numbers[1])
print(numbers[5])
num = numbers[2]
print(num[1])
#or
print(numbers[2][1])


ch = numbers[-1]
print(ch)
print(ch[2])
#or
print(numbers[-1][2])

print(numbers[2][3])


#index using slicing method
district = ['Pune','Nashik','Mumbai','Thane','Nagpur']
print((district[1:4:1]))
print((district[1:-1:1]))
print((district[4:1:-1]))
print((district[-2:-4:-1]))
print(district[::-1])

#task
numbers = [10,20,[11,22,33,44,55,[1,2,3,4,5,6],66],30,40,50,60]
print(numbers)
print()
print(numbers[3])           #30
print(numbers[2][0])        #11
print(numbers[2][-2][2])    #3

print(numbers[3:6])         #30,40,50
print(numbers[1:6:2])       #20,30,50
print(numbers[2][1:4])      #22,33,44
print(numbers[2][-1:-6:-2]) #66,55,33
print(numbers[2][-2][::-1]) #6,5,4,3,2,1

#How to add data
'''
append = var.append()
insert = var.insert(index_no,value)         #Add before index number
extend = var.extend()
'''
#How to add data
#append                         #Always increases list length by 1.
numbers = [10,20,30,40,60]
numbers.append(70)
numbers.append([1,2,3,4,5])
print(numbers)
#Insert
numbers.insert(4,50)
print(numbers)
#Extend                     #Increases list length by the number of items in the iterable.
numbers.extend([66])                #It get object but that object should be iterable
print(numbers)

#How to remove data
#Remove                     #delete value by using value  and it remove the first occurance
numbers.remove(66)              
numbers.remove(10)
print(numbers)
#pop
numbers.pop(3)            #delete value by using index and return type of pop method is "any"
print(numbers)


# numbers.extend([1,3,4])     #if we give list thet not insert lsit only insert element
# print(numbers)

# #Task
# fail = ['Vaibhav','Rutik','Mayur','Pradip']
# passs = ['Sujay','Om','Vijay','Varun']

# print(fail)
# print(passs)
# num = fail.pop(1)
# print(fail)
# passs.append(num)
# print(passs)

fail = ['Vaibhav','Rutik','Mayur','Pradip']
passs = ['Sujay','Om','Vijay','Varun']

#name =  input("Enter the name :")
# index = fail.index(name)
# nm = fail.pop(index)
#var = passs.append(nm)

#var = passs.append(fail.pop(fail.index(name)))

# print(var)
# print(fail)
# print(passs)

#update
'''
Indexing=
syntax = var[index] = new_value
Slicing=
var[si:ei:sv] = [value]
'''

numbers = [10,202,30,40,50,20,60]
numbers[1] = 20
numbers[-2] = 666
print(numbers)

numbers[-1:-2] = 33,66
print(numbers)
print()

numbers = [10,20,30,44,55,60,70]
numbers[2:5] = [30,40,50]
print(numbers)

name = ["Harsh","Raj","Ram"]
name[0:2] = "Sham"
print(name)

print(numbers.count(20))
numbers.sort()
print(numbers)
numbers.reverse()
print(numbers)

num = [10,11,9,8,13]
numbers.sort(reverse=True)
print(numbers)