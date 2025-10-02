from tkinter import *

root = Tk()
root.title("Login app")
root.geometry("400x400")

frame = Frame(master=root, height=200, width=360, bg="cyan")

lbl1 = Label(frame, text="Full name")
lbl2 = Label(frame, text="Email id")
lbl3 = Label(frame, text="Password")

name_entry = Entry(frame)
email_entry = Entry(frame)
pass_entry = Entry(frame, show="*")

def display():
    name = name_entry.get()
    greet = "Hey!" + name
    message = "\nCongratulations! For your new account!"
    textbox.insert(END, greet)
    textbox.insert(END, message)

textbox = Text(root, bg="#BEBEBE", fg="black", height=5, width=45)

btn = Button(frame, text="Create Account", command=display, bg="red")

frame.place(x=20, y=0)
lbl1.place(x=20, y=20)
name_entry.place(x=150, y=20)
lbl2.place(x=20, y=60)
email_entry.place(x=150, y=60)
lbl3.place(x=20, y=100)
pass_entry.place(x=150, y=100)
btn.place(x=130, y=150)
textbox.place(x=20, y=220)

root.mainloop()