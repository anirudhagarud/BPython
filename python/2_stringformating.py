#String Formatting is a technique to format strings in Python. It allows you to create dynamic strings by inserting variables into a string template.
x = "Python"
print(x is not None)

product_name = "Mobile"
cost_price = 30000
manufacture_price = 25000
print("The cost price of {} is {} and the manufacturing price is {}".format(product_name, cost_price,manufacture_price))

print("The cost price of {0} is {1} and the manufacturing price is {2}".format(product_name, cost_price,manufacture_price))

print("The cost price of {product} is {cost} and the manufacturing price is {manufacture}".format(product=product_name, cost=cost_price, manufacture=manufacture_price))

bank_name = "Bank of India"
name = "Karan"
account_number = 123456789
balance = 10000
print("Bank Name: {}\nAccount Holder: {}\nAccount Number: {}\nBalance: {}".format(bank_name, name, account_number, balance))

#F -strings (formatted string literals) are a way to embed expressions inside string literals, using curly braces {}. They are prefixed with the letter 'f' or 'F'.

print(f"Bank Name: {bank_name}\n Account Holder: {name}\n Account Number: {account_number}\n Balance: {balance}")

#Task 
#Write a code to calculate total ticket cost

customer_name = input("Enter your name: ")
Number_of_ticket = int(input("Enter the total ticket sell: "))
total_cost = Number_of_ticket * 250
print(f"Total cinema hall tickets Sell is : {total_cost}")


#Task
#Write programm for Salary Slip Generator

Employee_name = input("Enter your Name: ")
Basic_salary = int(input("Enter salary: "))
hra = (Basic_salary * 0.2)
Da = (Basic_salary * 0.1)
gross_salary = Basic_salary + hra + Da
tax = (gross_salary * 8)/100
net_salary = gross_salary-tax

print(f"Basic_salary: {Basic_salary} hra: {hra} Da {Da} gross_salry: {gross_salary} tax : {tax} net_salary: {net_salary}")


#Task
#Area of cost painting
#A house owner want to calculate painting cost

Owner_name = input("Enter your name: ")
length_of_wall = int(input("Enter Length of wall: "))
Breadth_of_wall = int(input("Enter Breadth_of_wall: "))

painting_cost_per_aq_unit = 15

Total_area = length_of_wall * Breadth_of_wall

total_cost = Total_area * painting_cost_per_aq_unit 
print(f"Total_area :{Total_area} total_cost : {total_cost}")

#Task
#Online food order bill

customer_name = input("Enter yur name :")
Food_Item_Price = int(input("Enter food price: "))
Delivery_charges = 40
Gst = Food_Item_Price*0.05
total_bill = Food_Item_Price + Delivery_charges + Gst
print(f"Food item price is:{Food_Item_Price} Deliver chares taken : {Delivery_charges} Gst add upto: {Gst} Total food bill is: {total_bill}")

