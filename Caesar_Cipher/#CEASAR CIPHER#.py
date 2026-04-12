#CEASAR CIPHER#

#Instructions:  Your Task
# Define a function called caesar_cipher that accepts:
# a string text
# an integer shift
# Return a new string with each alphabetical character shifted by the shift amount.
# Keep the case (uppercase/lowercase) the same.
# Do not change non-letter characters like punctuation, spaces, or numbers.
# a string text
# an integer shift
# Concepts Tested
# String manipulation
# Character encoding with ord() and chr()
# Modulo math for wrapping the alphabet
# Control flow and logic
# Stretch Ideas
# Add a second function to decode messages by shifting in the opposite direction
# Allow the user to input text and shift value
# Handle very large or negative shift values
# Save the encoded message to a file
# Hints:

# Use ord() to get the Unicode value of a character.
# Use chr() to convert back to a character.
# Wrap around the alphabet using % 26 when needed.
# Make sure to handle both uppercase and lowercase letters correctly.

# import random
# import string

# def ceasar_cipher(): #what i started out with...
#         letters = list(string.ascii_lowercase + string.ascii_uppercase)
# for i in range(len(letters) + 3,-1,1):
#         every_third = letters[2::3]
#         return every_third

# print(ceasar_cipher())

# import string
# import random

# def ceasar_cipher(): #not right
#     letters = list(string.ascii_lowercase + string.ascii_uppercase)
#     every_third = letters[2::3]
#     print(every_third)
#     random_letter = random.choice(every_third)  # pick one random element
#     print("Random letter chosen:", random_letter)  
#     print("returns: ",return random_letter)
    
# print(ceasar_cipher())


# import string
# import random

# def ceasar_cipher(): #not right
# #     letters = list(string.ascii_lowercase + string.ascii_uppercase)
# #randomize the alphabet#
# random_letter = random.choice(every_third)  # pick one random letter

# #print from the alphabet, a random letter, print"random leter printed:  "#

# #then shift 3 letters to the right from the random letter#
# every_third = letters[2::3]

# print just the one letter after the shift, print"shifted to:"#

#     every_third = letters[2::3]
#     print("Every third letter:", every_third)
    
#     random_letter = random.choice(every_third)  # pick one random letter
#     print("Random letter chosen:", random_letter)  # print before returning
    
#     return random_letter  # return it separately

# # Call the function and print what it returns
# returned_letter = ceasar_cipher()
# print("Returned letter:", returned_letter)



# import string

# def ceasar_cipher(letter):
#     letters = list(string.ascii_lowercase + string.ascii_uppercase)
    
#     # Check if input is valid
#     if letter not in letters:
#         print("Invalid input. Please enter a letter.")
#         return
    
#     print("Input letter:", letter)
    
#     # Shift 3 to the right
#     shifted_index = (letters.index(letter) + 3) % len(letters)
#     shifted_letter = letters[shifted_index]
    
#     print("Shifted to:", shifted_letter)
#     return shifted_letter

# # Call the function with user input
# user_letter = input("Enter a letter: ")
# ceasar_cipher(user_letter)

# import string

# def ceasar_cipher(): stop after valid input
#     letters = list(string.ascii_lowercase + string.ascii_uppercase)
    
#     letter = input("Enter a letter: ")
    
#     if letter not in letters:
#         print("Invalid input. Please enter a letter.")
#         return
    
#     print("Input letter:", letter)
    
#     shifted_index = (letters.index(letter) + 3) % len(letters)
#     shifted_letter = letters[shifted_index]
    
#     print("Shifted to:", shifted_letter)
#     return shifted_letter

# ceasar_cipher()


# import string

# def ceasar_cipher(): #after input quits
#     letters = list(string.ascii_lowercase + string.ascii_uppercase)
    
#     while True:  # keep looping until valid input
#         letter = input("Enter a letter: ")
        
#         if letter in letters:
#             break  # valid input → exit loop
#         else:
#             print("Invalid input. Please enter a letter.")
    
#     print("Input letter:", letter)
    
#     # Shift 3 to the right
#     shifted_index = (letters.index(letter) + 3) % len(letters)
#     shifted_letter = letters[shifted_index]
    
#     print("Shifted to:", shifted_letter)
#     return shifted_letter

# ceasar_cipher()

# import string

# def ceasar_cipher(): return improper letter case
#     letters = list(string.ascii_lowercase + string.ascii_uppercase)
    
#     while True:
#         letter = input("Enter a letter (or type 'Q' to quit): ")
        
#         if letter.lower() == "Q":
#             print("Goodbye!")
#             break
        
#         if len(letter) == 1 and letter in letters:
#             print("Input letter:", letter)
            
#             shifted_index = (letters.index(letter) + 3) % len(letters)
#             shifted_letter = letters[shifted_index]
            
#             print("Shifted to:", shifted_letter)
#         else:
#             print("Invalid input. Please enter a single letter.")
 
# ceasar_cipher()

# import string

# def ceasar_cipher(): #What I was going for...#
#     lowercase = list(string.ascii_lowercase)
#     uppercase = list(string.ascii_uppercase)
    
#     while True:
#         letter = input("Enter a letter (or type 'Q' to quit): ")
        
#         if letter.lower() == "q":
#             print("Goodbye!")
#             break
        
#         if len(letter) == 1:
#             if letter in lowercase:
#                 shifted_index = (lowercase.index(letter) + 3) % 26
#                 shifted_letter = lowercase[shifted_index]
            
#             elif letter in uppercase:
#                 shifted_index = (uppercase.index(letter) + 3) % 26
#                 shifted_letter = uppercase[shifted_index]
            
#             else:
#                 print("Invalid input. Please enter a letter.")
#                 continue
            
#             print("Input letter:", letter)
#             print("Shifted to:", shifted_letter)
        
#         else:
#             print("Invalid input. Please enter a single letter.")

# ceasar_cipher()



def ceasar_cipher(text, shift):
    result = " "
#split text into characters#
    for char in text:
#convert character into unicode number#
        char_as_unicode = ord(char)
#shift unicode number by shift amount
        char_as_unicode += shift
#turn it back into a letter#
        shifted_char = chr(char_as_unicode)
#add the character to the shifted text variable
        result += shifted_char 
#return shifted result
    return result    

print(ceasar_cipher('p', 3)) 
print(ceasar_cipher('e', 3)) 
print(ceasar_cipher('a', 3))
print(ceasar_cipher('c', 3)) 
print(ceasar_cipher('e', 3))  

print(ceasar_cipher('s',-3)) 
print(ceasar_cipher('h',-3)) 
print(ceasar_cipher('d',-3))
print(ceasar_cipher('f',-3)) 
print(ceasar_cipher('h',-3))  
#
#