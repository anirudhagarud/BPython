# '''method = method is a function that belongs to a specific object or class, defining the actions that object can perform
#     syntax = var.method()
# '''
# name = "vaibhav patil"
# print(name.upper())     #VAIBHAV PATIL
# print(name.lower())     #vaibhav patil

# institute = "the kiran academy"
# print(institute.capitalize())       #The kiran academy
# print(institute.title())            #The Kiran Academy

# password = "Anirudha"
# print(password.isalpha())

# password = "123456"             #True
# print(password.isnumeric())     #True
# print(password.isalnum())       #False

# password = "245AniRudha"        #False
# print(password.isnumeric())

# #casrfold = The casefold() method returns a string where all the characters are lower case.
# print(password.casefold())      #245anirudha

# print(password.isalnum())       #True
# print(password.isspace())       #False
# print(password.istitle())       #True
# print(password.islower())       #False
# print(password.isupper())       #False

# #replace
# print(password.replace("245","Garud"))

 #index
#name = "Vaibhav Patil"
# print(name.index("b"))        #def index(sub: str, start: Optional[int]=..., end: Optional[int]=..., /) -> int
# print(name.index("a"))
# print(name.index("a",7))        #index(string,start,end)

# print(name.index("a"))
# print(name.count("a"))


# name = "Anirudha Garud"
# print(name.index("a",name.index("a")))
# print(name.index("a",name.index("a",name.index("a")+1)))


#count
# name = "Anirudha Garud"
# print(name.lower().count("a"))       #def count(x: str, start: Optional[int]=..., end: Optional[int]=..., /) -> int
# print(name.count("a",1,6))        #count(String , Start ,end)
# print(name.count("a",-9,-3))

# #split
# print(name.split())         #def split(sep: Optional[str]=..., maxsplit: int=...) -> List[str]
name = " Raj,Rohan,Viraj,Sanjay"              #It can sep by using space 
#print(name.split())             #If we give "," then it can give output in on list not use sep

#name = "....#Pyt#hon#...."
#print(name.strip(".#"))
#print(name.rstrip("."))
#print(name.lstrip("."))
#print(name.strip("r"))
print()



#print(name.find("Rohan"))

#print(name.swapcase())          #convert uppercase into lowercase and lowaercase into uppercase


#Startwith
institute = "the kiran academy"
# print(institute.startswith("k",4,5))
# print(institute.startswith("y",16))
# #Endwith
# print(institute.endswith("d",12,14))
# print(institute.endswith("y"))
# print(institute.endswith("d"))

# #Join
#print('..'.join('the'))

# details = ["Rahul","Manohar","Vijay"]
# fullname = " ".join(details)
# print(fullname)

#Center
print(institute.center(47,"-"))
print(institute.center(len(institute)+5,'#'))


# #EX = Split and Join
# fullname = "Rahul Manohar Raut"
# all_names = fullname.split()
# print(all_names)

# data = ["Rahul","Manohar","Raut"]
# fname = " ".join(data)
# print(fname)