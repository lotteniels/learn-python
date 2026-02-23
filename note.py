# a class called dice, method called roll
# whenever you call this method it should print a turple
# a turple cant be changed.like a readonly list

import random


class Dice:
    def roll(self):
        first = random.randint(1,6)
        second = random.randint(1,6)
        return first, second


dice_roll = Dice()
men = dice_roll.roll()
print(men)
