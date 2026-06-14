#!/usr/bin/env python3
"""
As a user, one should be able to:
Build a book object
Call to turn a book page
Create Book class:
__init__:
title: Require user to input
page_count: Require user to input
Properties:
page_count:
Ensure it is an integer
if not print “page_count must be an integer”
Methods:
turn_page():
Will print “Flipping the page...wow, you read fast!”
"""

class Book:
    def __init__(self, title, page_count):
        self.title = title
        self.page_count = page_count

    @property
    def page_count(self):
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        print("Flipping the page...wow, you read fast!")


if __name__ == "__main__":
    title = input("What is the title of the book? ")
    page_count = int(input("How many pages does the book have? "))

    book = Book(title, page_count)
    book.turn_page()