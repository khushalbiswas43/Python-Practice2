import pyperclip
import os

FILE_NAME = "passwords.txt"

def save_password():
  website = input("\nEnter the website: ")
  password = input("\nEnter the password: ")
  with open(FILE_NAME, "a") as f:
    f.write(f"{website} <||> {password}\n")

def get_password():
  website = input("\nEnter the website: ")
  
  with open(FILE_NAME, "r") as f:
    for line in f:
      if website in line:
        pyperclip.copy(line.split(" <||> ")[1])
        print("Password copied to clipboard.")
        return
  
  print("Password not found.")

def main():
  while True:
    print("\n1. Save a password")
    print("2. Get a password")
    print("3. Exit")
    choice = input("Enter your choice: ")
    
    if choice == "1":
      save_password()
    elif choice == "2":
      get_password()
    elif choice == "3":
      print("Exiting...")
      break
    else:
      print("Invalid choice. Please try again.")
 
main()