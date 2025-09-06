#!/usr/bin/env python3
# -*- coding:utf-8 -*-
'''
A python program that calculates the area of shapes like circle, triangle, square and rectangle

Author: Emmanuel Zoryiku
Date: 15th August,2025
file name: try2.py

'''
def area_cirlce(radius):
  '''
  A function to calculate the area of a circle
  '''
  PI = 3.145
  
  return PI * (radius ** 2)

def area_triangle(lenght, width):
  '''
  A function to calculate the area of a triangle
  '''
  return lenght * width

def area_square(lenght):
  '''
  A function to calculate the area of a square
  '''
  return lenght ** 2

def area_triangle(Height, base):
  '''
  A function to calculate the area of a triangle
  '''
  return 0.5 * base * Height

def main():
  print("\nWelcome to my python program that calculates the area of shapes\n")
  
  while True:
    choice = input(
            "Please choose a shape to contiune\n"
             "1.square\n"
              "2.triangle\n"
              "3.Circle\n"
              "4.Quite\n"
              "Enter your choose: "
              ).strip().lower()
    
    if choice in ('1', "square"):
      while True:
        lenght = input("\nEnter the lenght: " )
        try:
          lenght = int(lenght)
          
          area = area_square(lenght) 
          print(f"Area = {area}cm") 
          
          break
        except ValueError:
          print("\nInvalid number")
          
    elif choice in ('2', "triangle"):
      while True:
        Base = input("\nEnter the base: " )
        try:
          Base = int(Base) 
          break
        except ValueError:
          print("\nInvalid Base number") 
      while True:
        try:
          Height = input("\nEnter height")
          Height = int(Height)
             
          break
        except ValueError:
          print("Invalid Height number")    
      area = area_triangle(Base, Height)
      print(f"Area = {area}cm")  
         
    elif choice in ("3", "Circle"):
      while True:
        radius = input("\nEnter radius: ")
        try:
          radius = float(radius)
          
          area = area_cirlce(radius)
          print(f"Area = {area}cm")
          break
        except ValueError:
          print("\nInvalid radius Input")
          
    elif choice in ("4", "Quite"):
      print("\nGOODBYE")
      break
    else:
      print(f"\n{choice} is an invalid choice ")                 
        
if __name__ == "__main__":
  main()        
  
  
  

           