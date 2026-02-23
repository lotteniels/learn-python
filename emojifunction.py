
#image convertor function
def image_convertor(message):
    words = message # .split() splits the message
    emojis = {
        ':)': '😊',
        ':(': '☹'
    }
    outcome = ''
    for splits in words:
        outcome += emojis.get(splits, splits)#+"" for space
    return outcome
    print(outcome)


print(image_convertor('''
  hey :)
  it's been a while 
  i've missed you :(
'''))

# how to handle errors
# so the "exit code" should be 0 to have no errors
# to handle the errors you have to the "try except" method
# for example
try:
   age =  int(input("your age:"))
   print(age)
   pay = 2000
   income = pay/age
   print(age)
except ZeroDivisionError:
    print("age cant be 0!!!")
except ValueError:
    print("wrong value type!!!")
#your code doesnt have to crash because of a simple error
#instead use try except method to displAY an ERROR message

