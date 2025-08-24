#break statement
i=1
while i<6:
    print(i)
    if i==3:
        break
    i+=1

#continue statement
i=0
while i<6:
    i+=1
    if i==3:
        continue
    print(i)

fruits=["apple","banana","cherry"]
for x in fruits:
    print(x)

fruits=["apple","banana","cherry"]
for x in fruits:
    if x=="banana":
        break
    print(x)

for x in range(6):
    print(x)

for x in range(2,6):
    print(x)

for x in range(2,30,3):
    print(x)

#nested loop
adj=["one","two","three"]
fruits=["apple","banana","cherry"]

for x in adj:
    for y in fruits:
        print(x,y)

def fun():
    a=10
    b=20
    c=a+b
    print(c)
fun()