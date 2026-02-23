
for stuffs in " python" :
    print(stuffs)

for letters in ["james",1 ,3, "school"]:
    print(letters)

for numbers in range(0,16,2):
    print(numbers)

prices= [10,20,30]
total = 0
for price in prices:
    total += price
print(total)


#nested loops
for x in range(3):
    for y in range(3):
        print(f'({x}, {y})')

numbers = [5,2,5,2,2]
for num in numbers:
    for fig in 'x':
        print(fig * num)

# or
numbers = [5,2,5,2,2]
for num in numbers:
    correct = ""
    for fig in range(num):
        correct += '*'
    print(correct)