r=10
a=0
b=1
c=[]
for i in range(r):
    c.append(a)
    a,b=b,a+b
print(c)