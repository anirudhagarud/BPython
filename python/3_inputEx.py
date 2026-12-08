# # Input
# variable =  input("Enter tour name :")
# print("User name is : ",variable)

# square1 = int(input("Enter number 1: "))
# square = square1 * square1
# print(f"Square of two number is :{square}")

#Eval 
Number = eval(input("Enter : "))
print(type(Number))
print(Number)

# Type casting
# num  = 100              #object
# print(type(num))        #class 'int'
# num = float(num)        #class(float)
# print(num)
# print(type(num))        #class 'float'

# num = "19.9"       string 19.0 is not convert to int but it can convert into float
# num = "23"         string 23 is convert to int or float
# nu = "99"
# print(type(nu))
# nu = float(nu)
# print(nu)
# print(type(nu))

# #Write a program to print account details -
# account_holder_name = input("Enter your name: ")
# account_number = int(input("Enter your acount number: "))
# deposit_recive = int(input("Enter amount to depoist : "))
# to = 50000
# total_balance = to + deposit_recive
# print()
# print(f"Acount holder name : {account_holder_name}\n {deposit_recive} Recive to the Account number:{account_number} \n Balnce : {total_balance}")

# #task ex - 
# #Data
# n1 = 10
# n2 = 20
# n3 = 54
# #Logic
# mean = (n1 + n2 + n3)/3
# #Output
# print(f"Total avg of {n1} , {n2} and {n3} is : {mean}")

#Write a code to cal profit persentage
# Cost_price = eval(input("Enter the amount : "))
# Mrp  = eval(input("Enter the final amount :"))
# Profit = Cost_price - Mrp
# Discount_persentage = Profit/Cost_price*100
# print(Discount_persentage)

#Data
# Customer_name = input("Enter the customer name : ")
# Gold_rate_per_gram = eval(input("Enter Gold Rate : "))
# Gold_purchase = eval(input("Enter gold purchase : "))
# Gst  = eval(input("Enter Gst Persentage :"))
# Making_charges = eval(input("Enter the Making charges : "))

# #Logic
# Gold_price = Gold_purchase * Gold_rate_per_gram
# Making_value = Gold_price * Making_charges /100
# total_amount = Gold_price + Making_value  
# Gst_price = total_amount * 3/100
# Final_Bill = total_amount +Gst_price

# #Output
# print(f'''
# Customer name : {Customer_name}
# Gold Per gram rate : {Gold_rate_per_gram}
# Gold Purchase : {Gold_purchase}
# Gst : {Gst}
# Making charges : {Making_charges}

# Final Bill : {Final_Bill}
# ''')

#Write a programm to cal compund interset
Principal_amount = eval(input("enter principal amout :"))
Annual_interset_rate = eval(input("Enter interset rate :"))
Time_period = eval(input("Enter time period :"))
coumpund_interset = Principal_amount * (1 + Annual_interset_rate/100)**Time_period - Principal_amount
print(f'''
Principal Amount :{Principal_amount}
Annual Interset Rate :{Annual_interset_rate}
Time Period :{Time_period}
Coumpund Interset :{coumpund_interset}
''')