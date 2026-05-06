# -*- coding: utf-8 -*-
"""
Created on Tue May  5 22:49:30 2026

@author: HP
"""

#imported functions
import random
import os
import time


# choices
spsl = ('STONE', 'PAPER', 'SEASOR')

print("""Enter
              0 : - for stone
              1 : - for paper
              2 : - for seasor
              quit : - for quit""")

while True:
    time.sleep(2)
    user = input("\nenter your choise \n")
    try:
        if user == "quit":
            print("you choose to quit")
            time.sleep(1)
            os.system("cls")
            break
        
        else:
            select = spsl[int(user)]
            
            print(f"you choose {select}")
            
            comp = random.choice(spsl)
            print(f"aponent choose {comp}")
            
            if select == comp:
                print("match drow")
            elif select == "STONE" or comp == "PAPER":
                print("computer won")
            elif select == "STONE" or comp == "SEASOR":
                print("you won")
            elif select == "PAPER" or comp == "STONE":
                print("you won")
            elif select == "PAPER" or comp == "SEASOR":
                print("computer won")
            elif select == "SEASOR" or comp == "STONE":
                print("computer won")
            elif select == "SEASOR" or comp == "PAPER)":
                print("you won")
    except:
        print("Enter a valid input")
