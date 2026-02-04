file = open("Example.txt", "w")
file.write("This is an example of writing to a file.\n")
file.write("We are writing content into a file using write().")
file.close()

print("File created and content written successfully.")


# Explanation:
# open() function is used to create a file in write mode ("w"). 
# write() method writes the specified content into the file.
# Finally, the file is closed using close() method to ensure data is saved properly.    