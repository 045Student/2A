def fact(n):
    fact = 1
    for i in range(1, n+1):
        fact *= (i)
    return fact


print(fact(4))


def rev(s):
    i = len(s)-1
    str = ''
    while i >= 0:
        str = str+s[i]
        i -= 1
    return str


print(rev('sakshi'))


def even():
    a = []
    a = [j for j in range(1, 101) if j % 2 == 0]
    print(a)


even()


def minmax(a):
    return min(a), max(a)


print(minmax([1, 2, 3, 4, 5]))


def celsius_to_fahrenheit():
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C is {fahrenheit}°F")


celsius_to_fahrenheit()
