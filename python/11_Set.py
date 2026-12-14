#SET = Set is collection of coma sep values with in {}
#Set is mutable and Hetrogineus collection of element but it only stored immutable element

s = {1,2,3,(11,22,33),"Python","Rohan",11.90,22.45,True}
print(s)

#Operation -- Methods
#add()
s.add(35)   #add 35 after 3

#Remove
s.remove(3)     #Remove 3
#s.remove(300)   If element is not available then it show error.

#Pop
s.pop()         #It remove first elment#

#Discard
s.discard(35) #Remove 35
s.discard(500) #If element is not available then it cant show error like remove.

print(s)

#Intersection       It showa comman element
b1348 = {"Sujay","Ajay","Rahul","Pramod","Shubham"}
b1352 = {"Kunal","Shivam","Rahul","Pramod","Shubham","Dev"}
b1358 = {"Umesh","Shubham","Pramod","Vijay","Ganesh"}

b = b1348.intersection(b1352,b1358)
print(b)

#Difference     It shows not comman element
a = {1,2,3,4}
b = {1,5,6,7}
n = a.difference(b)
s = b.difference(a)
print(n)
print(s)

#Symmetric_differece
u = {1,2,3,4}
y = {1,5,6,7}
j = u.symmetric_difference(y)
v = y.symmetric_difference(u)
print(j)
print(v)

#Update  -- method modifies a set in place by adding all unique elements from one or more iterables.
s9 = {1,2,3,4,5}
s8 = {9,8,7}
o1 = s9.update(s8)
print(o1)
print(s8)
print(s9)
