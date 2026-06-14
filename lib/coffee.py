#!/usr/bin/env python3
"""
Build a coffee object
Call to tip for the coffee
__init__:
size: Require user to input
price: Require user to input
Properties:
Size
Ensure size is either Small, Medium, or Large
If not print “size must be Small, Medium, or Large”
Methods:
tip():
Will print “This coffee is great, here’s a tip!”
Will increase price by 1 
"""

class Coffee:
    def __init__(self, size, price):
        self.size = size
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value in ["Small", "Medium", "Large"]:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price += 1

if __name__ == "__main__":
        size = input("What size of coffee would you like? (Small, Medium, Large) ")
        price = float(input("What is the price of the coffee? "))

        coffee = Coffee(size, price)
        coffee.tip()    