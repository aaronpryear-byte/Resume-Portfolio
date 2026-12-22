#Aaron Pryear
#COP1000
#Module 6 _ Magic 8-ball
#This program is like a Magic 8-ball. The user can ask any yes or no question and the program will give a random answer.

#User's welcome message
print("Welcome to the Magic 8-ball, v1.0.")
print("Ask the Magic 8-Ball any yes or no question.")
print("Or type 'quit' at any time to exit the program.")

import random

#Array of all possible answers for user
answers = [
    "It is certain.",
    "Without a doubt.",
    "Yes, definitely.",
    "Most likely.",
    "Signs point to yes.",
    "Ask again later.",
    "Cannot predict now.",
    "Concentrate and ask again.",
    "Don't count on it.",
    "My sources say no.",
    "Very doubtful.",
    "Outlook not so good."
]

#Ask user their first question
question = input("Ask your question: ")

#Keep looping until the user types quit
while question != "quit":

# Pick a random answer from the list
    answer = random.choice(answers)

# Show the answer to the user
    print("Magic 8-Ball says: " + answer)

# Ask for the next question
    question = input("Ask your question (or type 'quit' to exit): ")

print("Thank you for using the Magic 8-Ball, v.1.0!")