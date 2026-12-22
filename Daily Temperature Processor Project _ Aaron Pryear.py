#Aaron Pryear
#COP1000
#Module 5 _ Process Daily Temperatures
#Processes daily temperature readings from 15 stations

#User's welcome message
print("Welcome to the Temperature Processor, v1.0.")

#Outer loop to keep processing days
anotherDay = "yes"
while anotherDay == "yes":
    
    #Reset totals for each new day
    totalDay = 0.0
    totalNight = 0.0
  
  #Inner loop to collect 15 station readings
    for station in range(1, 16):
        print("Station", station)
        dayTemp = float(input("Please enter the daytime maximum temperature: "))
        nightTemp = float(input("Please enter the nighttime minimum temperature: "))
        totalDay = totalDay + dayTemp
        totalNight = totalNight + nightTemp
   
   #Calculate and display averages
    avgDay = totalDay / 15
    avgNight = totalNight / 15
    print("Your daytime average is:", round(avgDay, 1))
    print("Your nighttime average is:", round(avgNight, 1))
    
    #Ask if user wants to process another day
    anotherDay = input("Process another day? (yes/no): ")
    
#Thank you message for user
print("Thank you for using the Temperature Processor, v1.0!")