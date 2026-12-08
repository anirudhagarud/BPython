# #Calculate smiple interest
# customer_name = input("Enter name: ")
# principal_amount = int(input("Enter principal amount: "))
# rate_of_interest = int(input("Enter the rate of interset: "))
# Tpy = int(input("Enter the time: "))

# simple_interest = (principal_amount*rate_of_interest*Tpy)/100
# print(f'''
#     Customer name : {customer_name}
#     Principal Amount : {principal_amount}
#     Rate of Interset : {rate_of_interest}
#     Time period in year: {Tpy}
#     Simiple interset is : {simple_interest}
# ''')

# #Calculate the discount amount 
# Student_name = input("Enter student name: ")
# Roll_no = int(input("Enter the roll no: "))
# Course_name = input("Enter the course name: ")
# Course_fees = int(input("Enter the course fees"))
# Admission_fees = int(input("Enter the Admission Fees: "))
# Examination_fees = int(input("Enter the Examination Fees: "))
# Discount = float(input("Enter the Discount: "))
# Already_Paid = int(input("Enter value that already paid:"))

# Total_fees = Course_fees + Admission_fees + Examination_fees
# Discount_amount = (Total_fees*Discount)/100
# Final_fees = Total_fees - Discount_amount
# percentege_fee_paid = (Already_Paid/Final_fees)*100

# print(f'''
# student name     :{Student_name}
# roll no          :{Roll_no}
# course name      :{Course_name}
# Course Fees      :{Course_fees}
# Admission Fees   :{Admission_fees}
# Examination Fees :{Examination_fees}
# Discount         :{Discount}
# Already paid     :{Already_Paid}
# Final Fees       :{Final_fees}
# Persentage Fee Paid :{percentege_fee_paid}
# ''')

#Shopping mall billing system
# customer_name = input("Enter your name : ")
# Product_name = input("Enter Product name : ")
# Price_per_item = float(input("Enter Item Price : "))
# Quantity_purchased = int(input("Enter the Quantity : "))
# Discount_percentage = int(input("Enter the Discount : "))

# Total_price =Price_per_item  * Quantity_purchased
# Discount_amount = (Total_price * Discount_percentage)/100
# After_Discount_Bill = Total_price - Discount_amount
# Gst = After_Discount_Bill * 0.18
# Final_bill = Gst + After_Discount_Bill

# print(f'''
# customer Name         :{customer_name}
# Product Name          :{Product_name}
# Quantity Purchased    :{Quantity_purchased}
# Orginal Amount        :{Total_price}
# Discount Amount       :{Discount_amount}
# GST                   :{Gst}
# Final Bill            :{Final_bill}
# ''')

#Hotel Room booking calculator
# Customer_name = input("Enter customer name : ")
# Hotel_name = input("Enter Hotel name : ")
# Number_of_room_Book = int(input("Enter No of room book : "))
# Price_per_room_per_night = int(input("Enter the price per night: "))
# Number_of_nights = int(input("Enter Number of night: "))
# Discount_percentage = int(input("Enter Discount : "))

# Total_room_charge = Number_of_room_Book * Price_per_room_per_night * Number_of_nights
# Discount_amount = (Total_room_charge * Discount_percentage)/100
# After_discount_amount = Total_room_charge - Discount_amount
# Service_charge = (After_discount_amount*5)/100
# final_booking_amount = Service_charge + After_discount_amount

# print(f'''
# Customer Name                : {Customer_name}
# Hotel Name                   : {Hotel_name}
# Number of room Book          : {Number_of_room_Book}
# Number of Nights             : {Number_of_nights}
# Original Amount              : {Total_room_charge}
# Discount Amount              : {Discount_amount}
# Service Charge               : {Service_charge}
# final Booking Amount         : {final_booking_amount}
# ''')

#Car rental Billing system
# Customer_name = input("Enter customer name : ")
# Car_model = input("Enter Car model : ")
# No_of_rental_days = int(input("Enter Number of rental days : "))
# Daily_rental_charge = int(input("Enter Daily rental charge : "))
# Total_km_driven = int(input("Enter Total km driven : "))
# Charge_per_km = int(input("Enter Charge per km : "))


# Total_rental_charge = No_of_rental_days * Daily_rental_charge
# Total_Travelling_charge = Total_km_driven * Charge_per_km
# subtotal = Total_rental_charge + Total_Travelling_charge
# Gst = subtotal*0.18
# Payable_amount =  subtotal + Gst

# print(f'''
# Customer Name        :{Customer_name}
# Car Model            :{Car_model}
# Rental Days          :{No_of_rental_days}
# Charge Per KM        :{Charge_per_km}
# Daily Rental Charge  :{Daily_rental_charge}
# Kilometer driven     :{Total_km_driven}
# Rental Charge        :{Total_rental_charge}
# Travelling Charge    :{Total_Travelling_charge}
# GST                  :{Gst}
# Final Amount         :{Payable_amount}
# ''')


#Employee Travel Expense Calculator
# Emp_name = input("Enter Employee name : ")
# Emp_ID = int(input("Enter Employee ID"))
# No_of_travel_days = int(input("Enter Travel Days : "))
# Daily_food_allowance = int(input("Enter Dailly food Allowance : "))
# Hotel_charge_per_night = int(input("Enter Hotel Charge : "))
# Total_Travelling_Ticket_cost = int(input("Enter Travel Ticket Cost : "))
# Local_travel_Expenses = int(input("Enter Local Travel Expenses"))

# Total_food_allowance  = No_of_travel_days * Daily_food_allowance
# Total_Hotel_Expenses = No_of_travel_days * Hotel_charge_per_night
# Total_Travel_Expenses = Total_food_allowance + Total_Hotel_Expenses + Local_travel_Expenses + Total_Travelling_Ticket_cost

# ten_persent = Total_Travel_Expenses*0.1
# Reimbursement_amount = (Daily_food_allowance * No_of_travel_days) + ten_persent

# Avg_Expenses_Per_Days = Total_Travel_Expenses / No_of_travel_days