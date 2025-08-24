list1=[100,200,300,400,500]

print(600 in list1)
print(700 in list1)
print(1040 in list1)
print(500 in list1)
print(900 in list1)
print(300 in list1)



#built-in functions:- len(),max(),min(),is,in

#tuple is ordered and unchangeable where as list is changable. Also list represented in [] brackets where as tuples in ()brackets.
mytuple=("apple","banana","watermelon")
print(mytuple)

#if we are having one value in tuple put , in the tuple 
tuple=("apple",)
print(type(tuple))  #correct one

tuple1=("apple")
print(type(tuple1))  #not correct 

#tuple constructor
tup=("zer","one","two")   
b=list(tup)     
print(type(b))
b[1]="apple"
#tup=tuple(b)
#print(tup)
#print(type(tup))

#from 26 to 32 line it works when we marks all lines as comment

thistuple=("apple","banana","cherry")
y=("orange",)
thistuple += y
print(thistuple)

#joining the tuple

tup1=("a","b","c")
tup2=(1,2,3)
tup3=tup1+tup2
print(tup3)

