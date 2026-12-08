#List Method
name = ['Rahul','Harish','Viraj','Om','Harish']
name.append('Sahil')
name.remove('Viraj')
name.extend('Viraj')
name.insert(3,'Sham')
name.index('Rahul')
name.pop(-1)
print(name.count('Harish'))

nu = name.copy()
print(name)

name.clear()
print(name)

number = [1,2,3,4,45]
number.sort()
number.reverse()
number.sort(reverse=True)
number.sort(reverse=False)