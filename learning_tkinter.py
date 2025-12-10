"""the use of import * is to import the whole module, otherwise we could just use import tkinter"""
"""because of the import * , we do not need to call winodw = tkinter.TK() as in turtle"""
from tkinter import *
"""pad x and pady is to make stuff look bulky """
"""or the usual import tkinker windows = tkinter.TK()"""
"""window here is like screen in turtle """
window = Tk()
window.title("My First GUI Program")
"""GUI means graphical user interface """
window.minsize(width=500, height=300)
my_label = Label(text="I am a label", font=("Courier", 24, "bold"))
"""without the pack function, what we wrote in my label won't show"""
"""There is an entire pack function and we can always read about it"""
"""expand in this case is a boleen function, where it takes yes or no. expand = True, output= Occupies the screen"""
"""when we click on the pack, most of the parameters dont show but **KW, so when we write the arguments they work"""
"""to change the text above, we can do that in two ways """
my_label["text"] = "New Text"
my_label.config(text="Not So New Text")
my_label.pack(expand=True)

"""to create a button """
"""do not forget to use the pack button to activate the button"""
"""to get the button to work as in event listeners in Turtle , we create a function"""
"""after creating the function, we also call only the name of the function and not the function, example below"""

input = Entry(borderwidth=20, insertwidth=10, width=20)
input.pack(expand=True)
""" input.get() activates whatever is written on the screen with the input method above """
input.get()


def button_clicked():
    """ here is to change the text above when i click the button"""
    my_label.config(text= input.get())
    my_label.pack(expand=True)
    print("Hallo World!")
    """then use the command to call it in as seen below"""


button = Button(text="Click", command=button_clicked)
button.pack(side="left")

"""as usual this keeps the window on screen"""
"""tkinter manager are pack, place and grid """
"""place ust places the value as soon as we specify it """
window.mainloop()
