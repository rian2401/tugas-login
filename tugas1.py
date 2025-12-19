import tkinter as tk
from tkinter import ttk, messagebox

def login(UserP, PassP):
    try:
        username = UserP.get()
        password = int(PassP.get())
        if username == "rian" and password == 12345678:
            messagebox.showinfo("Login Sukses", "Login Berhasil!")
        else:
            messagebox.showerror("Login Gagal", "Login Gagal.")
    except ValueError:
        messagebox.showerror("Login Gagal", "Password harus berupa angka.")
    except ValueError:
        messagebox.showerror("Login Gagal", "Login Gagal")
        return

root = tk.Tk()
root.title("Login")
root.geometry("300x300")

UserP = tk.StringVar()
PassP = tk.StringVar()

inputFrame = ttk.LabelFrame(root, text="Login")
inputFrame.pack(padx=10, pady=10, fill="x")

ttk.Label(inputFrame, text="Username :").grid(row=0, column=0, padx=5, pady=5, sticky="w")
ttk.Entry(inputFrame, textvariable=UserP, width=50).grid(row=0, column=1, padx=5, pady=5, sticky="w")

ttk.Label(inputFrame, text="Password :").grid(row=1, column=0, padx=5, pady=5, sticky="w")
ttk.Entry(inputFrame, textvariable=PassP, width=50).grid(row=1, column=1, padx=5, pady=5, sticky="w")

ttk.Button(inputFrame, text="Login", command=lambda: login).grid(row=3, column=0, sticky=tk.W, pady=4)



root.mainloop()