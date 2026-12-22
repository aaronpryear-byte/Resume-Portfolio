# Aaron Pryear
# COP1000
# Module 3 _ Get Music Details
# A program that retrieves metadata from an MP3 file

# import necessary libraries
import eyed3

# Welcome User Message
print ("Welcome to the Music Detail Retriever, v1.0.")

# Load MP3 file
UploadedMP3 = input()

# Create object from loaded mp3 file (using eyeD3)
audioFile = eyed3.load(UploadedMP3)

# eyeD3 loaded the metadata from the MP3 file, print info here
print(f"Title: {audioFile.tag.title}")
print(f"Artist: {audioFile.tag.artist}")
print(f"Album: {audioFile.tag.album}")
print(f"Genre: {audioFile.tag.genre}")
print(f"Track: {audioFile.tag.track_num}")

# User Thank You Message
print ("Thank you for using the Music Detail Retriever, v1.0!")