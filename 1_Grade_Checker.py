score = int(input("Enter your score: "))

if score >= 90:
    print("Grade: A")
    
elif score >= 80:
    print("Grade: B")
    
elif score >= 70:
    print("Grade: C")
    
elif score >= 60:
    print("Grade: D")
    
else:
    print("Grade: F")  
    
  

# Explanation:  
# input() takes the score from the user.

# int() converts the input into an integer.

# if-elif-else statements check the score range.

# Based on the condition, the corresponding grade is printed.