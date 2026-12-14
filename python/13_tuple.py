'''
Tuple =  Its store any type of data means it is Hetrogeieus type
        Its orederd and Immutable 
        Tuple stord Dupplicate value

        memory size is less as compare to list because it is immutable
'''

tup = (1, 2, 3,[1,8,9,7,5,1.3],4,'String',True, 7, 8, 9, 10)
print(type(tup))
print(tup)
#print(tup.index(6)) # it will give error because 6 is not present in tuple
print(tup.index(7))
print(tup.index('String'))
print(tup.count(9))

#indexing : single element var[index]
print(tup[3])
print(tup[3][2]) #nested indexing
print(tup[-5])
print(tup[-8][-6])

#Slicing : var[start:stop:step]
print()
print(tup[0:5:1])
print(tup[-1:-6:-1])        #Reverse Slicing

