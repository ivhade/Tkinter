from tkinter import *

FONT = ("Courier", 24, "bold")
root = Tk()
root.title("Code Camp Studies")
root.minsize(width=600, height=600)
my_label = Label(text="Hello World", font=FONT)
my_label.pack(expand=True)
"""my_label1 = Label(text="My name is Mo")
my_label2 = Label(text="             ").grid(row=0, column=1)

grid just arranges the text in lines 
.grid and my_label.grid are the same as seen
my_label.grid(row=0, column=0)
my_label1.grid(row=1, column=2)
"""

in_put = Entry()
in_put.insert(0, "Enter your name...: ")
in_put.pack(expand=True)
in_put.get()


def my_Click():
    """fg means color"""
    my_label.config(text= "hello " + in_put.get(), fg="red")


"""from observation you could just call methods without assigning them, unless it is necessary"""
"""padx and pady is to resize the button"""
Button(text="Click Me", padx=50, pady=0, command=my_Click, fg="red", bg="black").pack(side="left")

root.mainloop()
