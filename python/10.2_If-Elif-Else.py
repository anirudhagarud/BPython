# print("Start the programm")
# num = int(input("Enter the number :"))
# if num >0:
    
#     print(f"{num} is Positive number.")
# elif num<0:
#     print(f"{num} is Negative number.")
# else:
#     print(f"num is Zero")
# print("End the programm")

#Check mark
# marks = eval(input("Enter the marks: "))
# if marks>=90:
#     print("Grade is A+")
# elif marks>=80:
#     print("Grade is A")
# elif marks>=70:
#     print("Gtrade is B+")
# elif marks>=60:
#     print("Grade is B")
# else:
#     print("Grade is C")

#Check number divisibl by 3 and 5
# num = int(input("Enter the number :"))
# if num%3 ==0 and num%5 == 0:
#     print("{num} is divisible by 3 and 5")
# elif num%3 == 0:
#     print("{num} is divisible by 3")
# elif num%5 == 0:
#     print("{num} is divisible by 5")
# else:
#     print("Cant divisible by 3 and 5")

# #write a programm to 
# data = [10,20,30,6.7,8.9,4.5,"Raj","Pavan",7.1,88,"Python"]
# intt = []
# floaat = []
# strr = []
# for i in data:
#     if type(i) == int:
#         intt.append(i)
#     elif type(i) == float:
#         floaat.append(i)
#     else:
#         strr.append(i)
# print(intt)
# print(floaat)
# print(strr)

number = [11,22,33,[1,2,3],44,55,[4,5,6],[7,8],66]
num = []
for i in number:
    if type(i) == int:
        num.append(i)
    elif type(i) == list:
        for n in i:
            num.append(n)
print(num)

data = "Kunal@1234-raut#768"
cha = []
spchar = []
numbe = []
for i in data:
    if i.isalpha():
        cha.append(i)
    elif i.isdigit():
        numbe.append(i)
    else:
        spchar.append(i)

print(cha)
print(numbe)
print(spchar)
