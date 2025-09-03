class Student:
    def isadult(name, age):
        if (age > 18):
            print(name, "is adult")
    name = input("enter name")
    age = int(input("enter age"))
    isadult(name, age)
