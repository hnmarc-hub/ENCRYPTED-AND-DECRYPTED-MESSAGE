            # ONLINE EXAM SIMILATION
# Registered = input("Are you registered for Exam: (Yes/No):")
# Tuition_fee = input("Are The Tuition Paid Already?:): (Yes/No):")
# if Registered == "Yes" and Tuition_fee == "Yes":
#     print ("You're Cleared")
# elif Registered == "Yes" and Tuition_fee == "No":
#     print("Not Allowed into the Exam")
# elif Registered == "No" and Tuition_fee == "Yes":
#     print("Not Allowed into the Exam")
# else:
#     print("Not Allowed to come to School")

# ______________________________________________________________________________________

            # CHECKING NUMBERS
#########################3 

# number = float(input("Enter a Number of Your choice: "))
# if number > 0:
#     print("The Number is positive")
# elif number < 0:
#     print("The Number is Negative")
# else:
#     print("The Number is Neutral")

# ______________________________________________________________________________________

            # Grading System Similation
#################################
# Grades = float(input("Enter Your Grades: "))
# if Grades >= 80:
#     print("A")
# elif Grades >= 70:
#     print("B")
# elif Grades >= 60:
#     print("C")
# elif Grades >= 50:
#     print("D")
# else:
#     print("F")

# ______________________________________________________________________________________

            # SALARY GROWN (initial Salary is 100,000Frw)
#################################
# Year = float(input("Enter Your Year: "))
# if Year >= 10:
#     print(int((100000*0.5)+100000))
# elif Year >= 5:
#     print(int((100000*0.2)+100000))
# else:
#     print(int((100000*0)+100000))
            #________________ other way (2)
# new_salary = float(input("Enter Your Salary: "))
# Experience = int(input("Enter Your Experience: "))
# if Experience >= 10:
#     new_salary = new_salary + (0.5*new_salary)
#     print(f"Your New Salary is {new_salary}Frw")
# elif Experience >= 5:
#     new_salary = new_salary + (0.2*new_salary)
#     print(f"Your New Salary is {new_salary}Frw")
# else:
#     print(f"Your New Salary is {new_salary}Frw")
#_____________________________________________________________-

            ##DAYS OF WEEK

# Day: str = input("Enter Day: ")

# match Day:
#     case "1":
#         print("Monday")
#     case "2":
#         print("Tuesday")
#     case "3":
#         print("Wednesday")
#     case "4":
#         print("Thursday")
#     case "5":
#         print("Friday")
#     case "6":
#         print("Saturday")
#     case "7":
#         print("Sunday")
#     case _:
#         print("Invalid Input")
        

#________________________________________________
# menu: str = input("Choose a category:\n1. Drinks\n2. Food\n3. Desserts\nEnter choice: ")

# match menu:
#     case "1":
#         print("Drinks Menu:")
#         print("1. Water - Frw1")
#         print("2. Soda - Frw2")
#         print("3. Juice - Frw3")

#     case "2":
#         print("Food Menu:")
#         print("1. Burger - Frw5")
#         print("2. Pizza - Frw8")
#         print("3. Pasta - Frw7")

#     case "3":
#         print("Desserts Menu:")
#         print("1. Ice Cream - Frw3")
#         print("2. Cake - Frw4")
#         print("3. Pie - Frw4")

#     case _:
#         print("Invalid choice. Please select 1, 2, or 3.")
#_____________________________________________--            
# Traffic_light = input("Enter Color Representing Traffic Light: ")

# match Traffic_light:
#     case "Red" | "red":
#         print("Please Stop the vehicle")
#     case "Yellow" | "yellow":
#         print("Please Go Slow!")
#     case "Green" | "green":
#         print("Please start Moving")
#     case _:
#         print("you entered an invalid input!")
#_______________________________________________
# redit_score = int(input("Enter Your Credit Score: "))

# match redit_score:
#     case score if score >= 750:
#         print("Excellent Credit Score")
#     case score if score >= 700:
#         print("Very Good Credit Score")
#     case score if score >= 650:
#         print("Good Credit Score")
        #example addition
# def my_function(x,y):
#   return x + y

# x = int(input("enter the first number: "))
# y = int(input("enter the second number: "))

# result = my_function(x,y)
# print("Result: ", result)
#____________________________________________________
#         #example
# def myfunction(name, age):
#   print(f"Hello {name}. You are {age} Years old.")

# myfunction("liam", 25)
# myfunction("Jenny", 50)
# myfunction("Luke", 70)
#____________________________________________________
import tkinter as tk
from tkinter import messagebox
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Protocol.KDF import PBKDF2
import base64

def generate_key(password, salt):
   
    return PBKDF2(password, salt, dkLen=32)
    
def encrypt_messge(password, message):
     
    salt = get_random_bytes(16)
    
    key = generate_key(password, salt)
    
    cipher = AES.new(key, AES.MODE_EAX)
    
    ciphertext, tag = cipher.encrypt_and_digest(message.encode())
    
    return{
        "salt": base64.b64encode(salt).decode(),
        "nonce": base64.b64encode(cipher.nonce).decode(),
        "ciphertext": base64.b64encode(ciphertext).decode(),
        "tag": base64.b64encode(tag).decode()
    }
    
def decrypt_message(password, encrypted_data):
    salt = base64.b64decode(encrypted_data["salt"])
    nonce = base64.b64decode(encrypted_data["nonce"])
    ciphertext = base64.b64decode(encrypted_data["ciphertext"])
    tag = base64.b64decode(encrypted_data["tag"])
        
    key = generate_key(password, salt)
        
    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    
    decrypted = cipher.decrypt_and_verify(ciphertext, tag)
    
    return decrypted.decode()
last_encrypted = None
def encrypt():
    global last_encrypted
    password = password_entry.get()
    message = message_entry.get("1.0", tk.END).strip()
    
    if not password or not message:
        messagebox.showwarning("Input Error", "Please enter both password and message.")
        return
    
    last_encrypted = encrypt_messge(password, message)
    
    encrypted_text.delete("1.0", tk.END)
    encrypted_text.insert(tk.END, str(last_encrypted))
    encrypted_text.delete("1.0", tk.END)
        
def decrypt():
    if last_encrypted is None:
        messagebox.showwarning("No Data", "Please encrypta message first.")
        return
    password = password_entry.get()
    if not password:
        messagebox.showwarning("Input Error", "Please enter the password.")
        return
    
    try:
        decrypted_msg = decrypt_message(password, last_encrypted)
        decrypted_text.delete("1.0", tk.END)
        decrypted_text.insert(tk.END, decrypted_msg)
    except Exception as e:
        messagebox.showerror("Decryptionb Error", "Incorrect password or tampared data.")
        
root = tk.Tk()
root.title("Secure AES-256 Encryptor")

tk.Label(root, text="Step 1: Enter Password:").grid(row=0, column=0, sticky="w", padx=10)
password_entry = tk.Entry(root, width=50, show="*")
password_entry.grid(row=0, column=1, pady=10, padx=10)

tk.Label(root, text="Step 2: Message to hide:").grid(row=1, column=0, sticky="nw", padx=10)
message_entry = tk.Text(root, height=4, width=50)
message_entry.grid(row=1, column=1, pady=5, padx=10)

tk.Button(root, text="...ENCRYPT MESSAGE...", command=encrypt, bg="#e1e1e5").grid(row=2, column=1, sticky="ew", pady=5)

tk.Label(root, text="ENCRYPTED METADATA:").grid(row=3, column=0, sticky="nw", padx=10)
encrypted_text = tk.Text(root, height=6, width=50, fg="blue")
encrypted_text.grid(row=3, column=1, pady=5, padx=10)    

tk.Button(root, text="...DECRYPT MESSAGE...", command=decrypt, bg="#e1e1e5").grid(row=4, column=1, sticky="ew", pady=5)

tk.Label(root, text="ENCRYPTED METADATA:").grid(row=3, column=0, sticky="nw", padx=10)
decrypted_text = tk.Text(root, height=4, width=50, fg="green")
decrypted_text.grid(row=5, column=1, pady=5, padx=10)    

root.mainloop()