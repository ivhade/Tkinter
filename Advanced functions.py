"""dont forget args  return tuples, tuples come in () as opposed to lists []"""


def add(*args):
    sum = 0
    for n in args:
        sum += n
    return sum


go = add(1, 2, 3)
print(go)

"""kwargs returns dictionaries """


def calculate(**kwargs):
    print(kwargs)


# kwargs mean key word arguments

calculate(add=3, multiply=5)


# this turns into a dictionary. key and value output {'add': 3, 'multiply': 5}
def calculate(**kwargs):
    print(kwargs["add"])


calculate(add=3, multiply=5)
"""output = 3"""


def calculate(n, **kwargs):
    n += (kwargs["add"])
    print(n)


calculate(2, add=3, multiply=5)


# output 5

def calculate(n, **kwargs):
    n += (kwargs["add"])
    n *= (kwargs["multiply"])
    print(n)


""" the out put here = 25 because it added 2 + 3, then added the output of 5 and multiplied it by 5 = 25"""
calculate(2, add=3, multiply=5)

"""using advanced functions and arguments with class and how to make methods that do not pop properties 
like tkinter.label()"""
"""class Car:
    def __init__(self, **kw):
        self.make = kw["make"]
        self.model = kw["model"]

my_car = Car()
"""

"""class Car:
    def __init__(self, **kw):
        self.make = kw["make"]
        self.model = kw["model"]


my_car1 = Car(make="Nissan", model="GT-R")
print(my_car1.model)
"""


class Car:
    def __init__(self, **kw):
        self.make = kw.get("make")
        self.model = kw.get("model")


my_car1 = Car(make="Nissan", )
print(my_car1.model)

"""the benefit of get as opposed to [] used in the other function, if a parameter is missing as seen in the example, 
it prints none as opposed to error. """

"""Here is a prime example of function, args and kwargs together """


def all_aboard(a, *args, **kw):
    print(a, args, kw)


all_aboard(4, 7, 3, 0, x=10, y=64)

"""output : 4 (7, 3, 0) {'x': 10, 'y': 64}"""

"""Functions without a name is called lamdbda """
"""functions are obects in python and we can pass function into a function"""
"""for example"""


def square(a):
    return a * a


result = square(5)

"""so instead of defining the function as above, we can define a function when we want to use it"""

f = lambda a: a * a
result1 = f(5)

g = lambda a, b: a + b
result2 = g(1, 4)

print(result, result1, result2)

"""NB, every digit represents a variable as 1 is to a and 4 is to b"""

""""""
nums = [3, 2, 6, 8, 4, 6, 2, 9]

"""the two functions below return the same result"""


def is_even1():
    for n in nums:
        if n % 2 == 0:
            return n


def is_even(n):
    return n % 2 == 0


# filter() is an inbuilt function in python that filters things, but it requires a function as defined above and what we want to filter
# list is what we want the output to be , for example we want the result to be in a list form

even = list(filter(is_even, nums))
print(even)

"""how to use lambda in a function """
# using the example above
even1 = list(filter(lambda n: (n % 2 == 0), nums))
print(even1)
"""making the number in the list double  i.e., 4, 12,16 etc"""


def update(n):
    return n * 2

"""like lamba map takes a function and the data """
double_even = list(map(update, even1))
print(double_even)

double_even_lambda = list(map(lambda n: n*2, even1))
print(double_even_lambda)

from tkinter import *
window = Tk()
window.title(" Place in Tkinter")
window.minsize(600,600)
my_label = Label(text= "I am coming Home",font= ("Arial", 24 ,"bold" ))
my_label.place(x=0,y=0)



window.mainloop()