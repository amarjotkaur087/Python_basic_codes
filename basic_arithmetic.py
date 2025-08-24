a=6
print("the type of a",type(a))
b= "Hello,world!"
print(b[0:5])  

c="hehe"
d=b[2:5]  #slicing print till those words and last no. if 5 it will not be printed it's bcz it's like 5-1=4 
e=c[0:2]
f=d+e   #string concatenation
print(f)
print(b[:5]) #slicing at the end
print(c[2:])  #slicing at the start
print(b[-5:-2])  #slicing in negative indexing form it start from backword from 1 counting it's also minus 1 in it
print(b[:-2])  #slicing at negative indexing the end
print(b[-8:])  #slicing negative indexing from the start
print(b.upper())   #print output in upper case
print(b.lower())   #print output in lower case
print(b.strip())   #in output remove unwanted spaces 
print(len(b))    #to check length of the input like how many characeters,numbers nd spaces and also many more
print(b.replace("H","J"))   #for replacing the string
