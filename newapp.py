import Modules
print(Modules.lbs_to_kg(70))

#or we could just import the neccesary files
from Modules import kg_to_lbs
print(kg_to_lbs(70))

from Modules import find_max
listnum = [9,8,0,5,70]
maximum = find_max(listnum)
print(maximum)


# #package is a folder to keep modules files.
# to create a package choose the package option.it automatically creates the __init__.py file.

#because the shipping module is in a package, you cant copy or move it directly into any file. unless you pass through the ecommerce package
import ecommerce.shipping
total = ecommerce.shipping.shipping_cost(20)
print(total)


from ecommerce.shipping import shipping_cost
print(shipping_cost(30))




import random
#this is to generate random numbers
for i in range(3):
    #print(random.random())
    print(random.randint(10,60))
    #this is to generate random numbers within a range of integer numbers

members = ['james', 'djo', 'ten', 'fuck you']
list = random.choice(members)
print(list)

dice1 = [1,2,3,4,5,6]
dice2 = [1,2,3,4,5,6]
dicerand1 = random.choice(dice1)
dicerand2 = random.choice(dice2)

print(f'({dicerand1} , {dicerand2})')



