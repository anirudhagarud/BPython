# #2.Slicing = It is used to access multiple char.
#  #syntax = start_index : 
# name  = "RajeshKumar"
#  #index -----> var[index]
# print(name[2])
#  #Sliing ----> var[si:ei;step]
# print(name[0:6:1])
# print(name[0:-5:1])
# print(name[2:-5:1])
# print(name[-3:-1:-1])
# print(name[-1:-4:-1])

# institute = "the kiran academy"
# #syntax ---> var[si:ei:st]
# print(institute[4:-8:1])
# print(institute[-1:-8:-1])
# print(institute[-9:-14:-1])

# lang ="python programming language"
#print(lang[7:18:1])
#print(lang[-1:-9:-1],"t")
# print(lang[0:6])            #straight
# print(lang[-22:-28:-1])     #Reverse
#print(lang[-8:-1:1])    #"e"  is not print

# print(lang[-10:6:-1])
# print(lang[-8::1])     #"len function can print full string"
# print(lang[5:-len(lang):-1])

# name= "RajeshKumar"
# #Start index = 0 (forword direction)
# print(name[2:6:1])
# print(name[:6:1])
# #Start index (reverse)
# name = "RajeshKumar"
# print(name[-5:-2:1]) #kum
# print(name[-5::-1]) #get full string if we not give any parameter for end
# print(name[-5::1])  #with::-1 get reverse the string and with ::1 get forward string direction

# #start index
name = "Rajeshkumar"
# print(name[-3:-6:-1])   #muk
print(name[:6:-1])      #ramu

# #end index
# name = "Rajesjkumar"
# print(name[4:1:-1])
# print(name[4::-1])

# #Step Value
# name = "RajeshKumar"
# print(name[1:8:2])      #aehu
# print(name[1:8:]) #If we not give the step valu then it can get 1 step 

# Institute = "The Kiran Academy"
# print(Institute[0:4:])      #The
# print(Institute[4:9])       #Kiran
# print(Institute[-7:])       #Academy
# print(Institute[-1:-8:-1])      #If we not give -1 then it's also ok
# print(Institute[:-8:-1])
# print(Institute[2::-1])         #ehT  #Reverse the string "The"

# name = "Rahul Ramdas Bhagat"

# fname = name[-15::-1]
# print(fname)

# mname = name[-8:-14:-1]
# print(mname)

# lname = name[:-7:-1]
# print(lname)

# rename = name[::-1]

# print(f"{fname} {mname} {lname}")