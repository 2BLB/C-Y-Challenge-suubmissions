#Find the Max
#Write a function that takes a list of 
#numbers and returns the maximum value
#in the list--the largest number.

# find_max([4, 9, 1, 17, 2])   #Output : 17  
# find_max([-5, -9, -2, -12]) #Output :  -2  
# find_max([42])  #Output : 42



# Define a function called find_max that accepts a list of integers or floats.
def find_max(numbers):
      if not numbers:
          return None

      current_maximum = numbers[0]

      for number in numbers:
        if number > current_maximum:
            current_maximum = number

      return current_maximum
      
numbers = [4, 9, 1, 17, 2]
      
result = find_max(numbers) 
print("The maximum of the list is:", result)



def find_max(numbers):
    if not numbers:
        return None

    current_maximum = numbers[0]

    for number in numbers:
        if number > current_maximum:
            current_maximum = number

    return current_maximum

numbers = [-5, -9, -2, -12]

result = find_max(numbers)
print("The maximum of the list is:", result)



def find_max(numbers):
    if not numbers:
        return None

    current_maximum = numbers[0]

    for number in numbers:
        if number > current_maximum:
            current_maximum = number

    return current_maximum

numbers = [42]

result = find_max(numbers)
print("The maximum of the list is:", result)


def find_max(numbers):
    if not numbers:
        return None, None  

    current_maximum = numbers[0]
    max_index = 0

    for index in range(len(numbers)):
        if numbers[index] > current_maximum:
            current_maximum = numbers[index]
            max_index = index

    return current_maximum, max_index


numbers = [42, 88, 104, 365, 24, 7]
result_value, result_index = find_max(numbers)

print("The maximum of the list is:", result_value)
print("The index of the maximum is:", result_index)



def find_max(numbers):
    if not numbers:
        return None, None


    current_maximum = numbers[0]
    max_index = 0

    index = 0

    while index < len(numbers): #go through every position from 0 to the end
        if numbers[index] > current_maximum: #is the number larger than the current maximum it becomes the new max number
            current_maximum = numbers[index]
            max_index = index

        index = index + 1

    return current_maximum, max_index

numbers = [42, 88, 13, 7, 42, 50, 20, 365, 24, 848]
result_value, result_index = find_max(numbers)

print("The maximum of the list is:", result_value)
print("The index of the maximum is:", result_index)



# Return the largest number in the list.
# Do not use the built-in max() function — try to solve it manually using:
# A for loop to check each number
# A variable to track the current maximum
# Add error handling for empty list
# Allow the function to work with mixed positive and negative values
# Return both the max value and its index in the list
# Rewrite it using a while loop instead of a for loop
# Hint: You’ll need a variable to hold the current highest number as
# you loop through the list and update it whenever you find a bigger one.