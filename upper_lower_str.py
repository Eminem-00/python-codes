def str(s):
    upper_count = sum(1 for c in s if c.isupper())
    lower_count = sum(1 for c in s if c.islower())
    return upper_count, lower_count
s = input("Enter a string: ")
upper_count, lower_count = str(s)      
print(f"Uppercase letters: {upper_count}, Lowercase letters: {lower_count}")
