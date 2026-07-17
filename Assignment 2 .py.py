# ======================================================================
# ASSIGNMENT 2: PYTHON SOLUTIONS
# ======================================================================

# ----------------------------------------------------------------------
# PART 1: MULTIPLE CHOICE QUESTIONS (Commented out so the script runs)
# ----------------------------------------------------------------------
# 1.  d. 5
# 2.  b. True
# 3.  b. False
# 4.  a. 0
# 5.  d. 3
# 6.  b. True
# 7.  b. Else block is executed
# 8.  a. The condition evaluates to True
# 9.  c. 0 to 4
# 10. d. range(10,0,-1)
# 11. b. Condition always evaluates to True and no update to exit the condition
# 12. d. Exits the loop
# 13. d. As a placeholder in empty block
# 14. d. *
# 15. b. find() method
# 16. d. isdigit()
# 17. d. []
# 18. d. [78,87,66]
# 19. b. x[1] = 8
# 20. c. x.pop(0)
# 21. c. max(x)
# 22. c. b[-1][-1]
# 23. d. dict1.get('id')
# 24. c. dict1.update({'Dept': 'Finance'})
# 25. d. Old value gets replaces with new value
# 26. d. 0
# 27. c. Key-value pairs as tuples in dict_items
# 28. a. Keys
# 29. d. Unordered with no duplicates
# 30. b. Elements in A, but not in B
# 31. a. Mutable
# 32. d. String

# ----------------------------------------------------------------------
# PART 2: PROGRAMMING PROBLEMS
# ----------------------------------------------------------------------

print("--- Q33. Find all the indexes of 'p' ---")
s1 = 'practice is important to perfectly learn python'
indexes = [i for i, char in enumerate(s1) if char == 'p']
print(indexes)
print("\n")


print("--- Q34. Count Palindrome Strings ---")
words = ["aba", "1991", "hello", "a", "racecar", "coding"]
count = 0
for word in words:
    if len(word) > 2 and word == word[::-1]:
        count += 1
print("Number of valid palindromes:", count)
print("\n")


print("--- Q35. Unique Words starting with 'w' or 'W' (Length >= 4) ---")
s1 = "How much wood would a woodchuck chuck if a Woodcutter could chuck wood to build a wooden house to woo his wife"
words = s1.split()
unique_words = set()
for word in words:
    clean_word = word.strip(".,“”\"'")
    if len(clean_word) >= 4 and clean_word.lower().startswith('w'):
        unique_words.add(clean_word)
print(list(unique_words))
print("\n")


print("--- Q36. Character Count Dictionary ---")
s1 = "google.com"  
char_count = {}
for char in s1:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1
print(char_count)
print("\n")


print("--- Q37. Find the Costliest Product ---")
products = {'soap': 50, 'oil': 200, 'laptop': 60000, 'phone': 25000, 'mouse': 500}
costliest_product = max(products, key=products.get)
print(f"Costliest product is {costliest_product}.")
print("\n")


print("--- Q38. Remove Keys from Dictionary ---")
d = {'name': 'Kelly', 'age': 25, 'salary': 8000, 'city': 'New york'}
keys_to_remove = ['name', 'salary']
for key in keys_to_remove:
    d.pop(key, None)
print(d)
print("\n")


print("--- Q39. Countdown Timer ---")
num = 3  
while num >= 0:
    if num == 0:
        print("Blast!")
    else:
        print(num)
    num -= 1
print("\n")


def question_40_grade_checker():
    """WAP that continuously takes a student's marks and prints the grade."""
    print("Welcome to the grade checker program!")
    while True:
        marks = float(input("Enter your marks (0-100): "))
        if 90 <= marks <= 100:
            grade = "A+"
        elif 80 <= marks < 90:
            grade = "A"
        elif 70 <= marks < 80:
            grade = "B"
        elif 60 <= marks < 70:
            grade = "C"
        elif 50 <= marks < 60:
            grade = "D"
        else:
            grade = "Fail"
        print(f"Your grade is {grade}")
        
        choice = input("Do you want to check the grade for another marks?: ").strip().lower()
        if choice == "no":
            print("Thank you")
            break


print("--- Q41. FizzBuzz Game ---")
a = 15  
if a % 3 == 0 and a % 5 == 0:
    print("FizzBuzz")
elif a % 3 == 0:
    print("Fizz")
elif a % 5 == 0:
    print("Buzz")
else:
    print(a)
print("\n")


def question_42_password_auth():
    """WAP to create a password authentication system with 3 attempts."""
    correct_password = "securePassword123"
    attempts = 3
    while attempts > 0:
        user_input = input("Enter password: ")
        if user_input == correct_password:
            print("Access granted")
            break
        else:
            attempts -= 1
            if attempts > 0:
                print(f"Wrong password. You have {attempts} attempts left.")
    else:
        print("Access denied")


def question_43_coin_toss():
    """WAP to create a Simple Coin Toss Game using a while loop."""
    import random
    print("Welcome to the Simple Coin Toss Game!")
    while True:
        while True:
            guess = input("Guess 'heads' or 'tails': ").strip().lower()
            if guess in ['heads', 'tails']:
                break
            print("Invalid input! Please choose either 'heads' or 'tails'.")
        
        toss_result = random.choice(['heads', 'tails'])
        print(f"Coin shows: {toss_result}")
        
        if guess == toss_result:
            print("You guessed it right!")
        else:
            print("Wrong guess!")
            
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again == 'no':
            print("Thanks for playing!")
            break