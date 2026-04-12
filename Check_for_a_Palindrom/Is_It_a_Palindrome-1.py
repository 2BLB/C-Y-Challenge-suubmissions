# Is It a Palindrome?
# Problem
# Write a function that checks whether
# a given string is a palindrome — a word or
# phrase that reads the same backward as forward 
# (ignoring capitalization, spaces, and punctuation).

# is_palindrome("racecar") # Output: True
# is_palindrome("hello") # Output: False
# is_palindrome("A man a plan a canal Panama") # Output: True



# Define a function called is_palindrome that accepts a single string.
# def is_palindrome(text):

# Normalize the string by:
# Converting it to lowercase
# Removing spaces (and optionally punctuation)

#     normalized = text.lower().strip()

# # Reverse the normalized string and compare 
# # it to the original normalized version.
#     if  normalized == normalized[::-1]:
#         return True
#     else:
#         return False
    

# print(is_palindrome("racecar"))



# def is_palindrome(value):
#     cleaned = str(value).lower().replace(" ", "")
#     return cleaned == cleaned[::-1]

# print(is_palindrome("racecar"))
# print("Yes! It is a palindrome!")  
# print(is_palindrome("121"))     
# print(is_palindrome("123"))    
# print(is_palindrome("madam")) 
# print(is_palindrome("hello"))  
# print(is_palindrome("A man a plan a canal Panama"))  
# print(is_palindrome("777"))      

def is_palindrome(value):
    cleaned = str(value).lower().replace(" ", "")
    
    if cleaned == cleaned[::-1]:
        return "Yes, it's a palindrome!"
    else:
        return "No, it's not a palindrome."

print(is_palindrome("racecar"))
print(is_palindrome(123))



        
# def is_palindrome(text):
#     cleaned = ''.join(char.lower() for char in text if char.isalnum())
#     return cleaned == cleaned[::-1]

# print(is_palindrome("A man, a plan, a canal: Panama"))  # True


