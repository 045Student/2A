class Mammal():
    def walk(self):
        print("walking")


class dog(Mammal):
    def bark(self):
        print("bow")


class cat(Mammal):
    def meow(self):
        print("meow")


cat1 = cat()
cat1.walk()
cat1.meow()
