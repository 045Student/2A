def p1():
    num1 = int(input("enter a number"))
    num2 = int(input("enter a number"))
    op = input("enter operator")
    ops = {'+': num1+num2,
           '-': num1-num2,
           '*': num1*num2,
           '/': num1/num2,
           '%': num1 % num2
           }
    for key, value in ops.items():
        if (op == key):
            print(value)


def p2():
    a = int(input("enter a number"))
    if (a % 2 == 0):
        print("even")
    else:
        print("odd")


def p3():
    n = int(input('enter number'))
    for i in range(n+1):
        print(pow(i, 2))


def p4():
    s = input("enter a string")
    c = 0
    for i in s:
        if (i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u'):
            c += 1
    print(c)
    # print(type([]))


def p5():
    names = {"a": 18, "b": 9, "c": 19}
    for key, value in names.items():
        if (value >= 18):
            print(key)


def p6():
    str = 'sakshi'
    s = 'dha'
    print(str[0:-1]+s)
    # print(len((s.split()).strip()))


p1()
