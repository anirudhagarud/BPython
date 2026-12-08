#Python - Is a programming language that lets you work quickly and integrate systems more effectively.

''' 
    It is a high-level, interpreted, and general-purpose dynamic programming language that focuses on code readability.
    Python is dynamically typed and garbage-collected. It supports multiple programming paradigms,
    Including structured (particularly procedural), object-oriented, and functional programming.
'''
#Variable - Is a reserved memory location to store values.

''' 1.It's a alphanumeric name that starts with a letter or underscore.
    2.It should not start with numbers.
    3.It should not contain any special characters except underscore.
    4.Only use underscore to separate words in a variable name.
    5.It's case sensitive.
'''

# marks = 90                      #create the variable name marks and assign value 90 to it.
# print(marks)                    #show the output by print

# Marks = 100
# print(Marks)

# Marks_1 = 80
# print(Marks_1)

# print(marks,Marks,Marks_1,sep = " | ")      # Used a separator to separate the output values.
# #1marks = 40                     that can show error because variable name should not start with numbers.
#marks@maths = 88
#marks#physics = 90
#marks maths = 88
#marks-english = 90

#Print function - is used to display the output on the screen.

#Int 
#Float
#String
#Bool
#complex

var = 4

# var = 5.8
# print(type(var))

# var = "Python"

# print("Python \n Course")
#print("Python \t Course")

# course = "Data analytics"
# fees = 50000
# duration = "6 months"
# print(course,fees,duration)
# print("Course_Name:", course,"\n""\t", " Fees:", fees,"\n""\t" " Duration:", duration, sep=" | ")       # Used a separator to separate the output values.


# #\n is used for new line 
# #\t is used for tab the space between the words.


# Product_Name = "Laptop"
# Product_Price = 50000
# Product_Category = "Electronics"
# print("Product_name:",Product_Name,"\n""\t", "Product_Price:",Product_Price,"\n""\t" "Product_Category:",Product_Category)

# print()

# empid = 101
# emp_name = "John"
# emp_dept = "IT"
# emp_salary = 50000

# print(f"Employee_ID:-{empid} \nEmployee_Name:-{emp_name} \nEmployee_Department:-{emp_dept} \nEmployee_Salary:-{emp_salary}")

# print()
#f-stirng 
# print(f"Python  {var}")

# print("Product_name: {} product_Price: {}".format(Product_Price,Product_Name))
# print("Product_name",Product,"Product_Price",Product_Price)
# print(f"Product_name:-{Product_Name} \nproduct_Price:-{Product_Price} \nProduct_Category:-{Product_Category}")      #f-string is used to format the output values in a single line.

# #for loop - is used to iterate a block of code for a fixed number of times.
# for i in range(1,6):
#     if i == 4:
#         break
#     elif i == 2:
#         continue
#     print(i)

# #while loop - is used to iterate a block of code while a condition is true.
# i = 1
# while i <= 5:
#     if i == 4:
#         break
#     elif i == 2:
#         i += 1
#         continue
#     print(i)
#     i += 1

#Write code for cal marks
num = eval(input("Enter the number : "))
if num>50:
    print(f"{num} Number is greater then 50")
elif num>20:
    print(f"{num} Number is greater then 20")
elif num>10:
    print(f"{num} Number is greater then 10")
else:
    print(f"{num} Number is greater then 0")

num = eval(input("Enter the number : "))
if num>50:
    print(f"{num} greater then 50")
if num==50:
    print(f"{num} Equal to 50")
if num < 50:
    print(f"{num} is less then 50")