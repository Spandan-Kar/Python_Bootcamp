from tkinter import *
import turtle

window= Tk()
window.title("Spandan's GUI Program")
window.minsize(width= 500, height= 300)
window.config(padx=100, pady=200)

my_label= Label(text="Satan is King", font=("Arial",24,"bold"))
# my_label.pack() #expand= True
# my_label.place(x=0, y=0)
my_label.grid(row=0, column=0)
my_label.config(padx=50, pady=50)

# #Turtle Module
# spandan= turtle.Turtle()
# spandan.write("Balenciaga", font=("Courier",50,"bold"))

# my_label["text"]= "Satan is all powerful"
my_label.config(text= "Satan is all powerful")

def button_clicked():
    print("Satan bless us all")
    new_text= input.get()
    my_label.config(text= new_text)
    # my_label.config(text="Satan is impressed")

#Button
button= Button(text="Satan", command= button_clicked)
button.grid(column=1, row=1)

new_button= Button(text="Lucifer")
new_button.grid(column=2, row=0)


#Entry
input= Entry(width= 10)
# input.pack()
input.grid(column=2, row=2)
print(input.get())





window.mainloop()