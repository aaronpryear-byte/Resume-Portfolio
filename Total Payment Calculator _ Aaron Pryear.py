# Aaron Pryear
# COP1000
# Module 2 _ Calculate Total Payment

#Greeting to User
print ("Welcome to the Weekly Pay Calculator, v1.0.")

#User inputs below:
regHours = float(input("Please enter how many regular hours you have worked this week."))
overHours = float(input("Please enter how many overtime hours you have worked this week."))
hourlyWage = float(input("Please enter your regular hourly pay rate."))

#Calculations below:
totalHours= regHours+overHours
regPay= regHours*hourlyWage
overPay= overHours*hourlyWage*1.5
totalPay= regPay+overPay

#User outputs below:
print(f"{regPay:.2f}", end=" ")
print("is how much you have earned this week before overtime.")

print(f"{overPay:.2f}", end=" ")
print("is how much you have earned in overtime wages.")

print(f"{totalPay:.2f}", end=" ")
print("is the total payment you will recieve for all your hard work this week!")

#Thank you to User
print ("Thank you for using the Weekly Pay Calculator, v1.0.")