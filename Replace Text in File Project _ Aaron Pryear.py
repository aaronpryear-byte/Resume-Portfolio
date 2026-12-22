#Aaron Pryear
#COP1000
#Module 7 _ Replace Text in a File
#This program asks the user for a filename, verifies that the filename exists/prints an error and stop if it doesn't, opens the files, asks the user for two words, then searches words and the replacement words

import os

def main():
    #Display welcome message for the user
    print("Welcome to the File Text Search and Replcace Program, v1.0")
    print()

    #Ask the user for the filename to work with
    filename = input("Please enter the name of the text file to edit: ")

    #Verify that the file  exists before doing anything else
    if not os.path.exists(filename):
        print("Error: The file '" + filename + "' does not exist.")
        return  # stop the program here since there is nothing to do

    #Ask the user for the search word and the replacement word
    search_word = input("Enter the word you want to search for: ")
    replace_word = input("Enter the word you want to replace it with: ")

    #This is the name of the temp file updates are written to
    temp_filename = filename + ".tmp"

    #Try to open both files and catch any errors that might arise
    try:
        original_file = open(filename, "r")
        new_file = open(temp_filename, "w")
    except Exception as error:
        print("Error: Could not open the file. Details:", error)
        return

    #Read the original file one line at a time, NEVER THE WHOLE FILE AT ONCEE
    for line in original_file:

        #Check if the search word appears anywhere in this line
        if search_word in line:

            #Replace occurrences of the searched word until none are left
            updated_line = line
            while search_word in updated_line:
                #Find the position where the search word starts
                position = updated_line.find(search_word)

                #Grab part of the line that comes before searched word
                before_part = updated_line[:position]

                #Grab part of the line that comes after the searched word
                after_part = updated_line[position + len(search_word):]

                #Build a new line by joining the three pieces together
                updated_line = before_part + replace_word + after_part

            #Write this modified line to the new file
            new_file.write(updated_line)
        else:
            #No matches on this line, so write it into the new file unchanged
            new_file.write(line)

    #Close both files after finishing reading and writing
    original_file.close()
    new_file.close()

    #Remove the original file then rename the new file to replace it
    os.remove(filename)
    os.rename(temp_filename, filename)

    #Thank the user before the program ends
    print()
    print("All occurrences of '" + search_word + "' were replaced with '" + replace_word + "'.")
    print("Thank you for using the File Text Search and Replace program!")

#Run the program
main()