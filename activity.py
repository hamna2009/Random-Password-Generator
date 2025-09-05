import random
import string

len_pass = int(input("Enter the length of password: "))
strings = string.ascii_letters + string.digits + string.punctuation

#OR we can use: 1)strings = string.printable 
#2)strings="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()" if we dont want to use string module

password = ""
for i in range(len_pass):
  key = random.choice(strings)
  password += key

print("The generated password is", password)  

