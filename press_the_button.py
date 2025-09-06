# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
import random

name = "Amir"
money = 0
while True:
    rand_num = random.randint(1, 100)
    val = input("do you want to press the button???\n")
    if val == "no":
        print(f"you cash out with {money}")
        exit()
    
    if rand_num <= 50:
        print(f'{name} is now a girl')
        print(f'{name} cashed out with ${money}')
        exit()
    else:
        money = money + 1000000000
        print(f"{name}'s money is: $" + str(money))