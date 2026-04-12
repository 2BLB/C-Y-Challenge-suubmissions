# reverse_string:["hello"] # will output: olleh
# reverse_string:"Python" # will output: nohtyP


# def reverse(str): #had to research this one, the end="", prints out on one line#
#     for index in range(len(str)-1, -1,-1):
#         print(str[index], end="")

# string_to_be_reversed = "Thank you, that's it!"
# reverse(string_to_be_reversed)

        

# def reverse_string(): #works
#     string =  "now it's working" #input("Type in a word to be reversed...")
#     reverse_string = string[::-1]
#     print(reverse_string)

# reverse_string()


# def reverse_string(str): #confusing using a function in variable, does not work
#  # reverse_string the variable is set to an empty string#
#     reverse_string = ""

# #Loop through the string backwards, one index at a time.#
#     for index in range(len(str)-1, -1, -1):
# #                range(start, stop, step)      #
#      reverse_string += reverse_string(index)
#      return reverse_string
# string_to_be_reversed = "Hello"
# print(reverse_string(string_to_be_reversed))

# def reverse_string(text): #works
#     reversed_text = ""

#     for index in range(len(text) - 1, -1, -1):
#         if text[index].isalnum() or text[index] == " ": 
#             reversed_text += text[index]

#     return reversed_text

# print(reverse_string("That's just great!!!"))

   # slicing is a little less wordy; and 'it finishes faster, best for long strings, and doesn't use as much memory?'
#Lines22 result in an error. Lines 24-33 there is no space between the words.#
 

# print("Hello please and thank you!"[::-1]) #found this while researching