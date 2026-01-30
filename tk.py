import tkinter as tk
from tkinter import messagebox

def handle_login():
    username = username_entry.get()
    password = password_entry.get()
    
    # Placeholder logic for authentication
    if username == "admin" and password == "password":
        messagebox.showinfo("Login Success", "Welcome, admin!")
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")

root = tk.Tk()
root.title("Login Page")
root.geometry("300x200")
root.configure(bg="black")

tk.Label(root, text="Username", bg="black", fg="white").pack(pady=(20, 0))
username_entry = tk.Entry(root, bg="white", fg="black", insertbackground="black", relief="flat")
username_entry.pack(pady=5)

tk.Label(root, text="Password", bg="black", fg="white").pack()
password_entry = tk.Entry(root, show="*", bg="white", fg="black", insertbackground="black", relief="flat")
password_entry.pack(pady=5)

login_button = tk.Button(
    root, 
    text="Login", 
    command=handle_login, 
    bg="red", 
    fg="white", 
    activebackground="#cc0000", 
    activeforeground="white", 
    relief="flat",
    font=("Arial", 10, "bold")
)
login_button.pack(pady=20)

root.mainloop()
