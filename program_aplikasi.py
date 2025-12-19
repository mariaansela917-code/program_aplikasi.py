from subprocess import getoutput
import tkinter as tk
from tkinter import END

username = "maria"
password = "maria1234"

def proses_login():
    username = entry_username.get() # type: ignore
    password = entry_password.get() # type: ignore

    if username == "maria" and password == "maria1234":
        getoutput.delete("1.0", END)
        getoutput.insert(END , "Login Berhasil!\n")
    else:
        getoutput.delete("1.0", END)
        getoutput.insert(END , "Login Gagal Error! Coba lagi.\n")

# Membuat window utama
window = tk.Tk()
window.title("Program Login Sederhana")
window.geometry("300x259")

# Label dan Entry Username
label_username = tk.Label(window,text="Masukan Username")
label_username.pack()
entry_username = tk.Entry(window)
entry_username.pack()

# Label dan Entry Password
label_password = tk.Label(window,text="Masukan Password")
label_password.pack()
entry_password = tk.Entry(window, show="*")
entry_password.pack()

# Tombol Login
btn_login = tk.Button(window, text="Login", command=proses_login)
btn_login.pack(pady=10)

# Text Widget untuk output
getoutput = tk.Text(window, height=5, width=40)
getoutput.pack()

# Menjalankan aplikasi
tk.mainloop()