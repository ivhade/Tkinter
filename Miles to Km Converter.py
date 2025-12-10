from tkinter import *

FONT = ("Arial", 16, "normal")
window = Tk()
window.title("Mile to Km Converter")
window.minsize(width=280, height=90)

my_label1 = Label(text=f"is equal to         0               Km", font=FONT)
my_label1.place(x=30, y=80)


def calculate():
    n = int(Miles.get())
    p = lambda n: round((n / 0.621371),2)
    result = p(n)
    my_label1.config(text=f"is equal to        {result}            Km", font=FONT)


Miles = Entry(border=1, width=10, highlightcolor='blue')
Miles.place(x=110, y=40)
button1 = Button(padx=15, pady=2, text="Calculate", anchor="w", command=calculate)
button1.place(x=120, y=110)
my_label = Label(text="Miles", font=FONT)
my_label.place(x=210, y=40)

window.mainloop()
