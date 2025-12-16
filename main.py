from math import pow
from math import sqrt
from math import cbrt


number = int(input("Enter the number :"))

print(f"Value is : {pow(number , 5)}")

print(f"Value is : {sqrt(number)}")

print(f"Value is : {cbrt(number)}")

password = input("Enter your password :")

if(len(password)<=8):
    print(f"Appke account me chori hone wali he")
else :
    print("Will check and revert")

password_data = input("Enter your password :")

if(password_data.isalnum()):
    print("Password hase both numbr and alphbetics ")
else :
    print("Others")