# Name : Krishna Katiyar
# Enrollment no.: 0157AL231112
# Batch: 5th
# Batch time: 10:30 AM to 12:10 PM

"""
# CONDITIONAL STATEMENTS

# if else questions

# Q1: Check if a number is negative or positive
num = int(input("Enter a number: "))
if num < 0:
    print("The number is negative.")
else:
    print("The number is positive.")

# Q2: Check if a number is even or odd
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")

# Q3: Check for a leap year
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a leap year.")
else:
    print(year, "is not a leap year.")

# Q4: Find the greatest of two numbers
first_num = int(input("Enter the first number: "))
second_num = int(input("Enter the second number: "))
if first_num > second_num:
    print(first_num, "is greater.")
else:
    print(second_num, "is greater.")

# Q5: Check voting eligibility
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible for voting.")
else:
    print("You are not eligible for voting.")

# Q6: Check for vowel or consonant
char = input("Enter a character: ")
vowels = "aeiouAEIOU"
if char in vowels:
    print(f"\'{char}\' is a vowel.")
else:
    print(f"\'{char}\' is a consonant.")

# Q7: Check divisibility by 5
num = int(input("Enter a number: "))
if num % 5 == 0:
    print("The number is divisible by 5.")
else:
    print("The number is not divisible by 5.")

# Q8: Check the number of digits
num = int(input("Enter a number: "))
if 0 <= num <= 9:
    print("The number is a single digit.")
elif 10 <= num <= 99:
    print("The number is a 2-digit number.")
else:
    print("The number has more than 2 digits.")

# Q9: Check if a student is passing or failing (commented out)
# score = int(input("Enter the student's score: "))
# if score < 40:
#     print("The student has failed.")
# else:
#     print("The student has passed.")

# Q10: Check for multiples of both 3 and 7
num = int(input("Enter a number: "))
if num % 3 == 0 and num % 7 == 0:
    print(f"{num} is a multiple of both 3 and 7.")
else:
    print(f"{num} is not a multiple of both 3 and 7.")


# ladder if and nested if

# Q1: Find the greatest among three numbers
a = int(input("Enter the 1st number: "))
b = int(input("Enter the 2nd number: "))
c = int(input("Enter the 3rd number: "))
if a > b and a > c:
    print(a, "is the greatest.")
elif b > a and b > c:
    print(b, "is the greatest.") 
else:
    print(c, "is the greatest.")

# Q2: Classify a person's age
age = int(input("Enter the age: ")) 
if age < 13:
    print("This person is a child.")
elif age < 20:
    print("This person is a teenager.") 
elif age < 60:
    print("This person is an adult.") 
else:
    print("This person is a senior.") 

# Q3: Assign a grade based on marks
marks = int(input("Enter the marks: ")) 
if marks >= 90:
    print("Grade \'A\'")
elif marks >= 75:
    print("Grade \'B\'") 
elif marks >= 50:
    print("Grade \'C\'")
elif marks >= 35:
    print("Grade \'D\'")
else:
    print("Grade \'F\'")

# Q4: Determine the type of triangle
side1 = int(input("Enter the length of the 1st side: ")) 
side2 = int(input("Enter the length of the 2nd side: "))
side3 = int(input("Enter the length of the 3rd side: "))
if side1 == side2 and side2 == side3:
    print("It's an equilateral triangle.")
elif side1 == side2 or side1 == side3 or side2 == side3:
    print("It's an isosceles triangle.") 
else:
    print("It's a scalene triangle.")

# Q5: Check the type of a character
char = input("Enter a character: ")
if 'a' <= char.lower() <= 'z':
    if char.islower():
        print(f"\'{char}\' is a lowercase letter.")
    else:
        print(f"\'{char}\' is an uppercase letter.")
elif '0' <= char <= '9':
    print(f"\'{char}\' is a digit.") 
else:
    print(f"\'{char}\' is a special symbol.")

# Q6: Calculate electricity bill
units = int(input("Enter the number of units consumed: ")) 
bill = 0
if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + ((units - 100) * 7)
else:
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)

print("The bill amount is Rs", bill)
    
# Q7: Find the greatest number using nested if
a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
c = int(input("Enter 3rd number: "))
d = int(input("Enter 4th number: "))
largest = a
if b > largest:
    largest = b
if c > largest:
    largest = c
if d > largest:
    largest = d
print("The largest number is:", largest)

# Q8: Check for century and leap year
year = int(input("Enter a year: "))
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
if year % 100 == 0:
    print(f"{year} is a century year.")
    if is_leap:
        print(f"Also, {year} is a leap year.")
    else:
        print(f"But, {year} is not a leap year.")
else:
    print(f"{year} is not a century year.")
    if is_leap:
        print(f"However, {year} is a leap year.")
    else:
        print(f"And {year} is not a leap year.")

# Q9: Check BMI status
bmi = float(input("Enter BMI value: "))
if bmi < 18.5:
    print("BMI =", bmi, "- Underweight")
elif bmi <= 24.9:
    print("BMI =", bmi, "- Normal weight")
elif bmi <= 29.9:
    print("BMI =", bmi, "- Overweight")
else:
    print("BMI =", bmi, "- Obese")

# Q10: Find the smallest of three numbers
a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
c = int(input("Enter 3rd number: "))
smallest = a
if b < smallest:
    smallest = b
if c < smallest:
    smallest = c
print("The smallest number is:", smallest)

"""


# for loop questions
# # question 1: armstrong numbers b/w 100 and 999 
# for num in range(100, 1000):
#     temp = num
#     sum_of_cubes = 0
#     while temp > 0:
#         digit = temp % 10
#         sum_of_cubes += digit ** 3
#         temp //= 10
#     if sum_of_cubes == num:
#         print(num)

# question 2: display n prime numbers
# n = int(input("Enter the number of prime numbers to display: "))
# count = 0
# num = 2
# while count < n:
#     is_prime = True
#     for i in range(2, int(num**0.5) + 1):
#         if num % i == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print(num, end=" ")
#         count += 1
#     num += 1

# question 3: no divisible by 3 but sum of digits < 10

# print("Numbers divisible by 3 with a digit sum less than 10:")
# for i in range(1, 501):
#     if i % 3 == 0:
#         temp = i
#         digit_sum = 0
#         while temp > 0:
#             digit_sum += temp % 10
#             temp //= 10
#         if digit_sum < 10:
#             print(i)


# question 4: triangle with n height

# n = int(input("Enter the height of the triangle: "))
# for i in range(1, n + 1):
#     print(" " * (n - i) + "*" * (2 * i - 1))


# question 5: 
# sentence = input("Enter your sentence: ")
# sentence = sentence.lower()
# is_pangram = True
# for char_code in range(ord('a'), ord('z') + 1):
#     if chr(char_code) not in sentence:
#         is_pangram = False
#         break

# if is_pangram:
#     print("The entered sentence is a pangram.")
# else:
#     print("The entered sentence is not a pangram.")


# question 6: printtwin prime numbers b/w 1 and 100

# def is_prime(num):
#     if num <= 1:
#         return False
#     for i in range(2, int(num**0.5) + 1):
#         if num % i == 0:
#             return False
#     return True

# print("Twin prime numbers between 1 and 100:")
# for i in range(1, 99):
#     if is_prime(i) and is_prime(i + 2):
#         print(f"({i}, {i+2})")


# question 7: harshad number- no. divisible by sum of it's digits

# num = int(input("Enter a number: "))
# temp = num
# digit_sum = 0
# while temp > 0:
#     digit_sum += temp % 10
#     temp //= 10

# if num % digit_sum == 0:
#     print(f"{num} is a Harshad number.")
# else:
#     print(f"{num} is not a Harshad number.")
    

# question 8: Pascal's triangle upto n rows

# n = int(input("Enter the number of rows (>2): "))
# row = [1]
# print(row)
# for i in range(1, n):
#     next_row = [1]
#     for j in range(len(row) - 1):
#         next_row.append(row[j] + row[j+1])
#     next_row.append(1)
#     print(next_row)
#     row = next_row


# question 9: 1^2 + 2^2 + 3^2 + ... + n^2

# n = int(input("Enter a number: "))
# total_sum = 0
# for i in range(1, n + 1):
#     total_sum += i ** 2

# print("The sum of squares is:", total_sum)


# question 10: sum of factors of indivisual digits = number itself
## ex 1! + 4! + 5! = 145

# def factorial(n):
#     if n == 0:
#         return 1
#     result = 1
#     for i in range(1, n + 1):
#         result *= i
#     return result

# num = int(input("Enter a number: "))
# temp = num
# sum_of_factorials = 0
# while temp > 0:
#     digit = temp % 10
#     sum_of_factorials += factorial(digit)
#     temp //= 10
    
# if sum_of_factorials == num:
#     print(f"{num} is a strong number.")
# else:
#     print(f"{num} is not a strong number.")

"""
#while loop question

# Q11: Reverse a number and check if it's prime
num = int(input("Enter a number: "))
original_num = num
reversed_num = 0
while num > 0:
    digit = num % 10
    reversed_num = reversed_num * 10 + digit
    num //= 10

print(f"Original number is {original_num} and its reverse is {reversed_num}.")
 
is_prime = True
if reversed_num <= 1:
    is_prime = False
else:
    i = 2
    while i * i <= reversed_num:
        if reversed_num % i == 0:
            is_prime = False
            break
        i += 1

if is_prime:
    print(f"{reversed_num} is a prime number.")
else:
    print(f"{reversed_num} is not a prime number.")


# Q12: Sum of digits until total exceeds 100
total_sum = 0
while total_sum <= 100:
    num = int(input("Enter a number: "))
    temp_num = num
    digit_sum = 0
    while temp_num > 0:
        digit_sum += temp_num % 10
        temp_num //= 10
    
    total_sum += digit_sum
    print(f"The sum of the digits of {num} is {digit_sum}.")
    print(f"The current total sum is {total_sum}.")

print("The total sum has exceeded 100!")

# Q13: Check for a duck number
num = int(input("Enter a number: "))
is_duck = False
temp_num = num
while temp_num > 0:
    if temp_num % 10 == 0:
        is_duck = True
        break
    temp_num //= 10
    
if is_duck:
    print(f"{num} is a duck number.")
else:
    print(f"{num} is not a duck number.")


# Q14: Check for a happy number
num = int(input("Enter a number: "))
original_num = num
seen_numbers = set()
while num != 1 and num not in seen_numbers:
    seen_numbers.add(num)
    temp_num = num
    sum_of_squares = 0
    while temp_num > 0:
        digit = temp_num % 10
        sum_of_squares += digit**2
        temp_num //= 10
    num = sum_of_squares

if num == 1:
    print(f"{original_num} is a happy number.")
else:
    print(f"{original_num} is not a happy number.")

# Q15: Find the largest prime factor
num = int(input("Enter a number: "))
temp_num = num
largest_prime_factor = 1
i = 2
while i <= temp_num:
    if temp_num % i == 0:
        largest_prime_factor = i
        while temp_num % i == 0:
            temp_num //= i
    i += 1
print(f"The largest prime factor of {num} is {largest_prime_factor}.")


# Q 16: Check if a string is a palindrome
is_palindrome = False
while not is_palindrome:
    inp_string = input("Enter a string: ")
    reversed_string = inp_string[::-1]
    if reversed_string == inp_string:
        print(f"Stopped! \'{inp_string}\' is a palindrome.")
        is_palindrome = True
    else:
        print(f"\'{inp_string}\' is not a palindrome.")

# Q 17: Find the sum of digits until it's a single digit
num = int(input("Enter a number: "))
while num > 9:
    temp_num = num
    digit_sum = 0
    while temp_num > 0:
        digit = temp_num % 10
        digit_sum += digit
        temp_num //= 10
    num = digit_sum
print(f"The final single-digit sum is {num}.")


# Q 18: Collatz sequence
num = int(input("Enter a number: "))
while num != 1:
    print(num, end=" -> ")
    if num % 2 == 0:
        num //= 2
    else:
        num = 3 * num + 1
print(1)

# Q 19: Check for a Kaprekar number
num = int(input("Enter a number: "))
num_str = str(num)
num_digits = len(num_str)
square = num ** 2
square_str = str(square)

split_point = len(square_str) - num_digits
part1 = int(square_str[:split_point] or 0)
part2 = int(square_str[split_point:])

if part1 + part2 == num:
    print(f"{num} is a Kaprekar number.")
else:
    print(f"{num} is not a Kaprekar number.")

    
# Q20. ATM machine

print("Welcome to ATM.")
print("Please insert your card.")
correct_pin = 1234
attempts = 3
while attempts > 0:
    try:
        entered_pin = int(input("Enter your PIN: "))
        if entered_pin == correct_pin:
            print("PIN accepted.")
            balance = 10000
            while True:
                print("\nPlease select an option:")
                print("1. Withdraw Money")
                print("2. Check Balance")
                print("3. Deposit Money")
                print("4. Exit")
                option = input("Enter your option: ")
                if option == '1':
                    try:
                        amount = int(input("Enter amount to withdraw: "))
                        if amount > 0 and amount <= balance:
                            balance -= amount
                            print("Please collect your cash.")
                        else:
                            print("Invalid amount or insufficient balance.")
                    except ValueError:
                        print("Invalid input. Please enter a number.")
                elif option == '2':
                    print(f"Your balance is Rs {balance}.")
                elif option == '3':
                    try:
                        amount = int(input("Enter amount to deposit: "))
                        if amount > 0:
                            balance += amount
                            print("Thank you for your deposit.")
                            print(f"Your balance is now Rs {balance}.")
                        else:
                            print("Invalid amount.")
                    except ValueError:
                        print("Invalid input. Please enter a number.")
                elif option == '4':
                    print("Thank you for using the ATM.")
                    break
                else:
                    print("Invalid option. Please try again.")
            break
        else:
            attempts -= 1
            print("Incorrect PIN.")
            print(f"You have {attempts} attempts left.")
            if attempts == 0:
                print("Your card has been blocked.")
    except ValueError:
        print("Invalid input. Please enter a numerical PIN.")
        attempts -= 1
        print(f"You have {attempts} attempts left.")
        if attempts == 0:
            print("Your card has been blocked.")
"""
