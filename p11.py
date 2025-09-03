# exception handling
try:
    app = int(input("enter a number"))
    print(app)
except ValueError:
    print("invalid input")
finally:
    print("CLEANING ")
a = [2, 13, 5, 6, 7]
for i in a:
    print("x"*i)


for j in a:
    output = ""
    for count in range(j):
        output += "x"
    print(output)
max = a[0]
for i in a:
    if i > max:
        max = i
print(max)
