import string
import random

letters= list(string.ascii_lowercase)
print(letters)

b= list(string.ascii_uppercase)
print(b)

numbers= ['1','2','3','4','5','6','7','8','9']
symbols= ["!","@",'#','$','&','*']

print("Welcome to Password Generator")
nr_letters= int(input("How many letters do you want?"))
nr_numbers= int(input("How many numbers do you want?"))
nr_symbols= int(input("How many symbols do you want?"))

#Easy Level Coding
password= ""

for char in range(1,nr_letters+1):
    random_char= random.choice(letters)
    password += random_char

for char in range(1,nr_numbers+1):
    random_char= random.choice(numbers)
    password += random_char

for char in range(1,nr_symbols+1):
    random_char= random.choice(symbols)
    password += random_char

print(f"Your password is {password}")