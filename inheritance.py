#inheritance for reusing code
class Mammal:
    def breath(self):
        print("all mammals eat")

class Cat(Mammal):
    def meow(self):
        print("all cats meow")


class Dog(Mammal):
    pass

dog1 = Dog()
cat1 = Cat()

cat1.breath()
cat1.meow()
