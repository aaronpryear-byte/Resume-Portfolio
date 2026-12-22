#Aaron Pryear
#COP1000
#Module 5 _ Squares and Cubes
#this calculates the square and cube of all integers from 1 the user's entered number

#Welcome message for user
print("Welcome to the Squares and Cubes Calculator, v1.0.")

#Get input from user
num = int(input("Please enter an integer that you wish to square and cube: "))

#Loop through each number, then print the squares and cubes
for i in range(1, num + 1):
    square = i * i
    cube = i * i * i
    print(i, "\t", square, "\t", cube)

#Thank you message for user
print("Thank you for using the Squares and Cubes Calculator, v1.0!")