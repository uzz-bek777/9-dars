#1
for i in range(1, 22,2):
    if i % 2 != 0:
        print(i)
        
        
#2
b = 0
for i in range(5):
    a = int(input(f"{i+1}-sonni kiriting: "))
    b += a
print("Yig'indisi:", b)


#3
matn = input("Matn kiriting: ")
unlilar = "aeiouAEIOU"
for name in matn:
    if name in unlilar:
        print(name, end="")


#4
v = int(input("Son kiriting: "))
name1 = 1
for i in range(1, v+1):
    name1 *= i
print("Faktorial:", name1)


#5
sonlar = [-5, 3, -2, 7, 0, 4, -1]
for c in sonlar:
    if c > 0:
        print(c)