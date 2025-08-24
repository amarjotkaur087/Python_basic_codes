#if statement
#
a=33
b=200
if b>a:
    print("b is greater than a")

#elif statement (Else-if statement)

a=33
b=33
if(a>b):
    print("a is greater than b")
elif (a==b):
    print("a and b are equal")

#Example
a=33
b=200
if(a>b):
    print(a)
else:
    print(b)
#find greatest no.
a=9
b=10
c=5
if a>b and a>c:
    print("a is greater number")
elif b>a and b>c:
    print("b is greater number")
else:
    print("c is greatest number")

#elif statement
x=3
y=4
if x==0 and y==0:
    print("origin")
elif x<0 and y>0:
    print("point lies in first quadrant")
elif x>0 and y>0:
    print("point lies in second quadrant")
elif x<0 and y>0:
    print("point lies in third quadrant")
elif x<0 and y<0:
    print("point lies in fourth quadrant")
elif x>0 and y==0:
   print("point lies in x-axis")
elif x==0 and y>0:
    print("point lies in y-axis")
else:
    print("Incorrect input")

#Even odd
x=int(input("Enter a number:"))
if x%2==0:
    print("Even no.")
else:
    print("odd no.")

#table of 2
i=1
while(i<=10):
    print("2 X",i,"=",i*2)
    i=i+1
