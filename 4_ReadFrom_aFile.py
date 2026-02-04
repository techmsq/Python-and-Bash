file = open("Example.txt", "r")
content = file.read()
print(content)
file.close()

# Explanation:
# open() function is used to open a file in read mode ("r").    
# read() method reads the entire content of the file.
# Finally, the file is closed using close() method to free up system resources. 
