"""figure out how to add things to a list and how to refer to the index of <n unknown item in a list"""


list_items = []
game = True
while game:
    test = input(" write a number: ")
    list_items.append(test)
    if len(list_items) == 3:
        game = False

print(list_items)


#0,621371 miles = 1km

def calculate(n):
    p = n/0.621371
    return p

print(calculate(25))


