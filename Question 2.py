#!/usr/bin/env python3
# -*- coding:utf-8 -*-
'''
A python program that takes the lenght, width and thickness of a concreate slab in meters and calculates the number of bags of cement needed for it


Author: Emmanuel Zoryiku
Date: 15th August,2025
file name: try2.py

'''
def cal_volume(lenght, width, thickness):
  '''
  A fuction that calculates the volume of concreaye slab
  '''
  return lenght *width *thickness

def number_of_cement(volume):
  '''
  A function that calculates the number of cement bags needed per cubic volume
  '''
  return volume / 0.1

def main():
  print("\nWelcome to Volume and Concrete Estimation Program")
  
  while True:
    try:
      lenght = input("\nEnter lenght: ")
    
      lenght = int(lenght)
      break
    except ValueError:
      print(f"\n{lenght} is not valid as a length")
  
  while True:
    try:
      width = input("\nEnter width: ")
      
      width = int(width)
      break
    except ValueError:
      print(f"\n{width} is not valid as a width")
        
  while True:
    try:
      thickness = input("\nEnter thickness: ")
      
      thickness = int(thickness)
      break
    except ValueError:
      print(f"\n{thickness} is not valid as a thickness")    
      
  volume = cal_volume(lenght, width, thickness)
  
  numberOfBags = number_of_cement(volume)
  
  print(f"\nVolume = {volume}")
  
  print(f"\nNumber of cement bags needed is {numberOfBags}")      
  
if __name__ == "__main__":
  main()  