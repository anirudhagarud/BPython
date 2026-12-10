'''1) Number Classification
Write a programm to accept a list of integers and counts how many numbers are positive ,negative and zero
'''
num = [1,4,3,5,-3,-6,4,0,3,-3,5,5,-3,0]

Positive = negative = zero = 0 
for i in num:
    if i > 0:
        Positive += 1
    elif i <0:
        negative += 1    
    else:
        zero += 1
print("Positive Count :",Positive)
print("Negative Count :",negative)
print("Zero Count : ",zero)

'''2) Student Marks Analysis
You are given a list of marks for 10 students. Write a program to classify each
student's result using the following conditions

    Marks greater than or equal to 75: Distinction
    Marks greater than or equal to 60: First Class
    Marks greater than or equal to 40: Pass
    Marks below 40: Fail
Also, calculate the total number of students who passed and failed.
'''
marks = [95,65,78,34,64,77,86,91,23,99]
Pass = Fail  = 0 

for i in marks:
    if i >=75:
        print(f"{i} - Distinction")
    elif i >=60:
        print(f"{i} - First Class")
    elif i >=40:
        print(f"{i} - Second Class")
    else:
        print(f"{i} - Fail")
    
    if i>40:
        Pass +=1
    else:
        Fail +=1
print("Pass Student Count",Pass)
print("Fail Student Count",Fail)
    
'''Shopping Bill Calculator
    A customer purchases products with the following prices:
[450, 1200, 750, 2000, 300]
Write a program that calculates the total bill and applies a discount based on the
total amount:
• Total bill greater than or equal to ₹5,000: 20% discount
• Total bill greater than or equal to ₹3,000: 10% discount
• Otherwise: No discount
Display the original bill, discount amount, and final bill
'''
Bill = [450,1200,750,2000,300]
Total = 0
for i in Bill:
    Total +=i

if Total >= 5000:
    Discount = Total*0.20
elif Total >= 3000:
    Discount = Total*0.10
else:
    Discount = 0

print("Original Bill : ",Total)
print("After Discount : ",Discount)
print("Fianl Bill : ",Total-Discount)

'''Find Numbers Divisible by Multiple Values
    Given a list of integers:
    [12, 15, 20, 25, 30, 36, 40, 45, 50, 60]
Write a program to classify each number into the following categories:
• Divisible by both 3 and 5
• Divisible only by 3
• Divisible only by 5
• Not divisible by either 3 or 5
Display the count of numbers in each category
'''

divi = [12, 15, 20, 25,30, 36, 40, 45, 50, 60]
Divi3 = Divi5 = Divi35 = Ndiv35 = 0
for i in divi:
    if i%3==0 and i%5==0:
        Divi35 +=1
    elif i%3==0:
        Divi3 +=1
    elif i%5==0:
        Divi5 +=1
    else:
        Ndivi35 +=1
print(f"The count of Divisible by 3 & 5 : {Divi35}") 
print(f"The count of Divisible by Only 3 : {Divi3}")    
print(f"The count of Divisible by Only 5 : {Divi5}")    
print(f"The count of Not Divisible by 3 & 5 : {Ndiv35}")         

'''
Employee Salary Analysis
    An organization maintains a list of employee salaries:
    [18000, 25000, 45000, 32000, 15000, 60000, 28000]
Write a program to calculate the total salary expense and classify each employee:
• Salary below ₹20,000: Low Salary
• Salary from ₹20,000 to ₹40,000 inclusive: Medium Salary
• Salary above ₹40,000: High Salary
Also, count the number of employees in each category
'''

Emplo_Salary = [18000, 25000, 45000, 32000, 15000, 60000, 28000]
Low_Salary = Medium_Salary = High_Salary =0

for i in Emplo_Salary:
    if i >=40000:
        High_Salary +=1 
    elif i >= 20000 and i<=40000:
        Medium_Salary +=1
    else:
        Low_Salary +=1

print(f"Total count of High salary employee :{High_Salary}")
print(f"Total count of Medium Salary employee :{Medium_Salary}")
print(f"Total count of Low Salary employee :{Low_Salary}")

'''
Word Length and Character Classification
    Given the following list of words:
    ["Python", "AI", "Programming", "Data", "Loop", "Conditional", "Code"]
Write a program that checks each word and classifies it based on its length:
• Length less than 4: Short Word
• Length from 4 to 7: Medium Word
• Length greater than 7: Long Word
Also, count how many words start with an uppercase letter and how many
contain more than five characters
'''

wordL = ["Python", "AI", "Programming", "Data", "Loop", "Conditional", "Code"]
Short_Word = Medium_Word = Long_Word = five_chr = uppercase_count = 0 

for i in wordL:
    length = len(i)

    if length < 4:
        Short_Word += 1
    elif length >=4 and length <7:
        Medium_Word += 1
    elif length >=7 :
        Long_Word += 1

    if length >5:
        five_chr += 1

    if i[0].isupper():
        uppercase_count += 1

print(f"Uppercase Count is :{uppercase_count}")
print(f"Contain five Word Count is :{five_chr}")

'''
Product Price and Discount Analysis
    A store maintains a list of product prices:
    [199.50, 550.00, 1200.75, 80.00, 2500.00, 750.50]
Write a program that applies discounts to individual products:
• Price greater than or equal to ₹2,000: 25% discount
• Price greater than or equal to ₹1,000: 15% discount
• Price greater than or equal to ₹500: 10% discount
• Price below ₹500: 5% discount
Display each product's original price, discount amount, and final price. Also
calculate the total amount after discounts
'''

Product_price = [199.50, 550.00, 1200.75, 80.00, 2500.00, 750.50]
total_price = 0
for i in Product_price:
    total_price +=i

if total_price >= 2000:
    Discount = total_price*0.25
elif total_price >= 1000:
    Discouunt = total_price*0.15
elif total_price >= 500:
    Discouunt = total_price*0.10
else:
    Discount = total_price*5/100

print(f"Original Price : {total_price}")
print(f"Discount Amount : {Discount}")
print(f"Final Price : {total_price-Discount}")