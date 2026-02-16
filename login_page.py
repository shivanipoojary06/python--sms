import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

def login_window(on_success):
    root = tk.Tk()
    root.title("Admin Login")
    root.geometry("925x500+300+200")
    root.config(bg="#fff")
    root.resizable(False, False)

    # Login Image
    img = Image.open("login.jpeg")
    img = img.resize((400, 400))
    photo = ImageTk.PhotoImage(img)
    label_img = tk.Label(root, image=photo, bg="#fff")
    label_img.place(x=50, y=50)

    # Frame
    frame = tk.Frame(root, width=350, height=350, bg="white")
    frame.place(x=480, y=70)

    heading = tk.Label(frame, text='Admin Login', fg='#57a1f8', bg='white',
                       font=('Microsoft YaHei UI Light', 23, 'bold'))
    heading.place(x=50, y=5)

    # Username
    user = tk.Entry(frame, width=25, fg='black', bg='white',font=('Microsoft YaHei UI Light', 11))
    user.place(x=30, y=80)
    user.insert(0, 'username')

    # Password
    code = tk.Entry(frame, width=25, fg='black', bg='white', font=('Microsoft YaHei UI Light', 11))
    code.place(x=30, y=150)
    code.insert(0, 'password')

    # Bindings for placeholder behavior
    def on_enter_user(e):
        if user.get() == 'username':
            user.delete(0, tk.END)
            user.config(fg='black')
    def on_leave_user(e):
        if user.get() == '':
            user.insert(0, 'username')
            user.config(fg='grey')
    user.bind('<FocusIn>', on_enter_user)
    user.bind('<FocusOut>', on_leave_user)

    def on_enter_pass(e):
        if code.get() == 'password':
            code.delete(0, tk.END)
            code.config(fg='black', show='*')
    def on_leave_pass(e):
        if code.get() == '':
            code.insert(0, 'password')
            code.config(fg='grey', show='')
    code.bind('<FocusIn>', on_enter_pass)
    code.bind('<FocusOut>', on_leave_pass)

    # Signin button
    def signin():
        username_val = user.get()
        password_val = code.get()
        if username_val in ["", "username"] or password_val in ["", "password"]:
            messagebox.showerror("Error", "Please fill all fields")
            return
        if username_val == ADMIN_USERNAME and password_val == ADMIN_PASSWORD:
            root.withdraw()
            on_success(username_val)
        else:
            messagebox.showerror("Error", "Invalid credentials! Only admin can login.")

    tk.Button(frame, width=39, pady=7, text='Sign In', bg='#57a1f8',
              fg='white', border=0, command=signin).place(x=35, y=204)

    root.mainloop()