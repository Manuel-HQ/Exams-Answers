#!/usr/bin/env python3
# -*- coding:utf-8 -*-
"""
A simple program to determine if a number is even or odd.

Author: Emmanuel Zoryiku
Date: 14-08-2025
Name: prime.py

Program to determine if a number is even or odd.
 An even number is divisible by 2 with no remainder.
 An odd number is not.

"""

while True:
    number = input("Enter a number to check if it's odd or even (or 'q' to quit): ")

    if number.lower() == 'q':
        print("Goodbye!")
        break



    try:
        number = int(number)

        if number % 2 == 0 and number != 0:
            print(f"{number} is an even number.\n")

        elif number == 0:
         print("Number is zero")


        else:
            print(f"{number} is an odd number.\n")
    except ValueError:
        print("Invalid input. Please enter a valid number.\n")