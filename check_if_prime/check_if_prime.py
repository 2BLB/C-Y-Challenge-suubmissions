# Challenge: Prime Time???

# Write a function that checks whether a number is prime.
# A prime number is a number greater than 1 that has no 
# divisors other than 1 and itself.

# EXAMPLES:

# is_prime(2)     #Output: True 
# is_prime(11)  #Output: True  
# is_prime(15)  #Output: False  
# is_prime(1)  #Output:  False  
# is_prime(0) #Output:  False  

# Task:
# Define a function called is_prime that takes one integer as input.
# Accept user input and check multiple numbers in one run
def is_prime(n):    
# Return True if the number is prime and False otherwise.
# Use a loop to check divisibility — don’t use any external libraries or built-in prime checkers.
    if n <= 1:
        return False
# Improve performance by only looping up to the square root of the number
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True
        
# print(is_prime(7))

# Accept user input and... 
numbers = input("Enter numbers separate them by putting a space between them: ")

# check multiple numbers in one run
numbers = [int(x) for x in numbers.split()]

for n in numbers:
    if is_prime(n):
        print(n, "is prime")
    else:
        print(n, "is not prime")

# Write a second function that returns all prime numbers up to a given number
def all_primes_up_to(limit):
    primes = []

    for num in range(2, limit + 1):
        if is_prime(num):
            primes.append(num)

    return primes

print(all_primes_up_to(30))


# Save all prime results to a file
with open("prime_results.txt","w") as file:

    for n in numbers:
        if is_prime(n):
            file.write(f"{n} is prime\n")
        else:
            file.write(f"{n} is not prime\n")

print("Results saved to prime_results.txt")





