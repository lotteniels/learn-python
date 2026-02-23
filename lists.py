names = ['john','kofi', 'yaw',56]
print(names)
print(names[3])
#gives up to the last but 1 didgit
print(names[0:3])
#gives all elements in the list
print(names[:])

#find the largest number in a list
list1 = max([1,5,7,18,110,279997])
print(list1)

# or
num1 = [1,5,7,18,110,279997]
max = num1[0]
for lists in num1:
    for numbers in range(lists):
        if max < numbers:
           max = numbers
        else:
             lists += 1
print(max)

#2d listsss //matrix
matrix = [
    [1,2,3],
    [2,4,6],
    [1,1,0]
]
print(matrix)
print(matrix[1][2])

# nested loops
for row in matrix:
    for i in row:
        print(i)

#list method or functions
numbers = [1,7,0,9,3]
print(numbers)

#add number to back
numbers.append(8)
print(numbers)

#insert number anywhere
numbers.insert(3,16)
print(numbers)

#remove number
numbers.remove(0)
print(numbers)

#remove last number or any number
numbers.pop()
print(numbers)

#clear everything
#numbers.clear()
#print(numbers)

print(50 in numbers)
#print(numbers.index(50)) error

#sort ascending order
numbers.sort()
print(numbers)
#descending order
numbers.reverse()
print(numbers)
#copy
numbers2 = numbers.copy()
print(numbers2)

#duplicates
kinglist = [1,9,7,0,3,7,9]
nodup = []
for nums in kinglist:
    if nums not in nodup:
        nodup.append(nums)

print(nodup)


#turples
num = (1,2,3)
print(num.count(3))
#you cant modify anything in a turple

#unpacking
#a shortcut to reduce stress
#can be used in lists too
coordinates = (1,2,3)
x,y,z = coordinates
print(x,y,z)



#dictionary
customers = {
    'name' : 'Grace Adum',
    'address':"lotteniel52@gmail.com",
    'school ': 'legon'
}
#each key should be unique
print(customers['name'])

#no error if key isnt in use get method
print(customers.get('age'))
print(customers.setdefault('age', 50))
print(customers.get('age'))
customers["birthday"]= "12 jan 2004"
print(customers)


phone = input("give me your numbers")
dict = {
    "1": "one",
    "2": "two",
    "3": "three",
    "4": "four",
    "5": "five",
    "6": "six",
    "7": "seven",
    "8": "eight",
    "9": "nine"
}
output=""
for ph in phone:
    output += dict.get(ph,"!!") + "" #no yelling error message if its not in dict
    #add += if you want it to appear on same line
print(output)






