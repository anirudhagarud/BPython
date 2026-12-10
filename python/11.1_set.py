#Practice
#roll_no = {1,2,3,4,5,6,7,8}
#print(roll_no)

#Add
#add = roll_no.add(11)
#print(roll_no)

#Delete
# rem = roll_no.remove(8)
# print(roll_no)

branch1 = {"Data science","Data Analytis","Machine Learning"}
branch2 = {"Data science","Data Analytis","Machine Learning","Power BI","Aws","C","C++"}

c = branch1.intersection(branch2)
print(c)

d = branch1.difference(branch2)
print(d)

d1 = branch2.difference(branch1)
print(d1)

up = branch1.update(branch2)
print(branch1)

#union
u = branch1.union(branch2)
print(u)

#subset
o = branch1.issubset(branch2)
print(o)
p = branch2.issubset(branch1)
print(p)

#superset
su = branch1.issuperset(branch2)
print(su)

#Difference between union and update
#UPDATE
s1 = {10,20,30}
s2 = {40,50,60}
s1.update(s2)
print(s1)

#UNION
s1 = {1,2,3}
s2 = {4,5,6}
s = s1.union(s2)
print(s)

#Diff
#• Use union() when you need to keep your original sets intact for later use in your program.
#• Use update() when you no longer need the old version of the first set and want to save memory by avoiding creating a new object.

