import math
def slice_nedded(guest):
    return guest*2

def pizza_sliced(slices):
    return math.ceil (slices /8)

slices= slice_nedded(20)
pizzas= pizza_sliced(slices)
print(pizzas)



def area(length, width):
    return length*width
length= float(input("Enter the length of room: "))
width= float(input("Enter the width of room: "))
total= area(length, width)
print(f"The area of a room is {length*width} sqft.")

def add_tax(price):
    return price*1.8

total_paid_price= add_tax(5)
print(f"The total money u've to paid after tax is ${total_paid_price}")

