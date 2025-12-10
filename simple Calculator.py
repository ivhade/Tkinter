from tkinter import *

"""never use grid and pack in the same project, would never work"""

root = Tk()
root.minsize(width=300, height=400)
root.title("My First GUI Calculator")

Output = Entry(width=35, borderwidth=5)
"""column span is the length of the column"""
Output.grid(row=0, column=0, columnspan=3, padx=10, pady=10)
Output.get()


def button_click(n):

    current =Output.get()

    if current == '+':
        Output.delete(0, END)

        """WE CANCELLED OUT THE DELETE TO ENABLE THE KEY TAKE MORE THAN ONE ENTRY ON THE SCREEN EG 55"""
        """WE HAVE TO MAKE SURE THAT THE NUMBER GOES IN ORDER EG 108 DOESN'T APPEAR AS 801"""
        # Output.delete(0, END)

        current = Output.get()
        # DON'T FORGET THAT WE USE GET() TO GET THE VARIABLE TO APPEAR ON SCREEN LIKE PACK. SO IF WE NEEDED THIS FUNCTION
        # SOMEWHERE ELSE, WE WOULD USE GET.
        # WE THEN HAVE TO CHANGE IT TO STRINGS SINCE WE ARE CONCATENATING
        Output.delete(0, END)
        Output.insert(0, str(current) + str(n))
    else:
        current = Output.get()
        Output.delete(0, END)
        Output.insert(0, str(current) + str(n))


def add():
    global first_num
    first_num = Output.get()
    Output.delete(0, END)
    Output.insert(0, '+')
    """logic here is to get the output of one number  in a different function and another in another so it produces 
    different numbers """


def equall():

    second_number =int( Output.get())
    print(second_number)
    first_number = int(first_num)
    print(first_num)
    Output.delete(0, END)
    Output.insert(0,str( second_number + first_number))




def clearr():
    Output.delete(0, END)


"""lambda is used in this case to return  functions"""
button1 = Button(text=9, command=lambda: button_click(9), height=4, width=8)
button2 = Button(text=8, command=lambda: button_click(8), height=4, width=8)
button3 = Button(text=7, command=lambda: button_click(7), height=4, width=8)
button4 = Button(text=6, command=lambda: button_click(6), height=4, width=8)
button5 = Button(text=5, command=lambda: button_click(5), height=4, width=8)
button6 = Button(text=4, command=lambda: button_click(4), height=4, width=8)
button7 = Button(text=3, command=lambda: button_click(3), height=4, width=8)
button8 = Button(text=2, command=lambda: button_click(2), height=4, width=8)
button9 = Button(text=1, command=lambda: button_click(1), height=4, width=8)
button0 = Button(text=0, command=lambda: button_click(0), height=4, width=8)
button_plus = Button(text="+", command=add, height=4, width=8)
button_minus = Button(text="-", command=add, height=4, width=8)
button_multiply = Button(text="*", command=add, height=4, width=8)
clear = Button(text="clear", command=clearr, height=4, width=8)
equal = Button(text="=", command=equall, height=4, width=8)

button1.grid(row=1, column=0)
button2.grid(row=1, column=1)
button3.grid(row=1, column=2)

button4.grid(row=2, column=0)
button5.grid(row=2, column=1)
button6.grid(row=2, column=2)

button7.grid(row=3, column=0)
button8.grid(row=3, column=1)
button9.grid(row=3, column=2)

button0.grid(row=4, column=0)
equal.grid(row=4, column=1)
button_multiply.grid(row=4, column=2)

button_plus.grid(row=5, column=0)
clear.grid(row=5, column=1)
button_minus.grid(row=5, column=2)
"""if you want a column to occupy two columns, use column span 2 and hopefully theres row span"""
root.mainloop()

"""Consider working with a global variable"""
