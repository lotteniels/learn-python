# classes use capial letters
class Point:
    def move(self):
        print(2+3)

    def stop(self):
        print("ama is fione")


#then save the class under an object
point1 = Point()
point1.x = 90 #attribute
point1.move()

point2 = Point()
# print(point2.x)

##simple explanation
#so the class can have a simple method defined inside the body of the class and it can have attributes that can be set anywhere in the programs


#also
class Pointy:
    #you have to use a constructor
    def __init__(self,x,y):#constructor
        self.x = x
        self.y = y
    def play(self):
        print(2+3)

    def dont(self):
        print("ama is fione")


#then save the class under an object
point3 = Pointy(20,39)
# point1.x = 90 #attribute

print(f" point3.x =  {point3.x}")
point3.dont()


##example##
class Person:

    def __init__(self,name):
        self.name = name

    def talk(self):
        print(f'hi! {self.name}')


word = Person("grace attuah")
# print(word.name)
word.talk()