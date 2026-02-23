#if statements
isHot = False
isCold = False
if isHot:
    print('drink water')
    print('drink plenty water')
elif isCold:
    print('dont drink plenty water')

else:
    print('have a nice day')

# example
price = 1000000
goodCredict_Amount = price * (10/100)
badCredict_Amount = price * (20/100)
isGoodCredict = True

if isGoodCredict:
     msg= F'You need to put down 10% which is {goodCredict_Amount}'
else:
    msg= F'You need to put down 20% which is {badCredict_Amount}'

print (msg)

#LOGICAL OPERATORS
hasHighIncome = True
hasGoodCredict = True
if hasHighIncome & hasGoodCredict:
    print('Congrats, you are eligible for loan')
else:
    print('sorry, you are not eligible for loan')

#comparism
temp = input('What is the temperature')

if int(temp) != 30:
    print("it's a hot day")
elif int(temp) < 10:
    print("it's a cold day")
else:
    print("it's neither hot or cold")

#name= input('what is your name')
name = 's'*53
if len(name) < 3:
    print("name must be at least 3 characters")

elif len(name) > 50:
    print("name can be a max of 50 characters")

else:
    print("name looks good!")


weight = input('what is your weight')
choice = input("choose l if weight is in pounds or k if it's in kilogram")
KtoP = int(weight) * 2.20462
PtoK = int(weight)/ 2.2052
if choice == 'L':
   print(PtoK)
elif choice == 'k':
    print(KtoP)
