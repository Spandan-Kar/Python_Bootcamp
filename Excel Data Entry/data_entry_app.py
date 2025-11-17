import tkinter
from tkinter import messagebox
from openpyxl import load_workbook

root = tkinter.Tk()

A = load_workbook('my data.xlsx')
B = A['Registration']

def OnClick_Submit():
    name = name_textbox.get()
    email = email_textbox.get()
    phone = phone_textbox.get()

    if name and email and phone:
        B.append([name,email,phone])
        A.save('my data.xlsx')
        messagebox.showinfo("Status","Data Submitted")
    else:
        messagebox.showwarning("Warning","Fields left blank!")


root.geometry('600x600')

root.title("Student Registration Form")

name_label = tkinter.Label(root, text="Enter Name: ")
name_label.pack()
name_textbox = tkinter.Entry(root)
name_textbox.pack()


email_label = tkinter.Label(root, text="Enter Email: ")
email_label.pack()
email_textbox = tkinter.Entry(root)
email_textbox.pack()


phone_label = tkinter.Label(root, text="Enter Phone: ")
phone_label.pack()
phone_textbox = tkinter.Entry(root)
phone_textbox.pack()

submit_button = tkinter.Button(root, text='Submit', command=OnClick_Submit)
submit_button.pack()
root.mainloop()