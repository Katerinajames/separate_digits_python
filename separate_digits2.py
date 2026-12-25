
while True:
    x = input("Enter a number: ")
    
    # Check if the input contains only digits
    if x.isdigit():
        break
    else:
        print("Please enter a valid positive integer (digits only)!")

# Print digits separated by *
print("*".join(x))
        
        
         





