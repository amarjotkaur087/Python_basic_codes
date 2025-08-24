#fibonaccai series 
r=10
a=0
b=1
c=[]
for i in range(r):
 c.append(a)
 a,b=b,a+b
print(c)

#paindrome number
n=int(input("Number:"))
temp=n
rep=0
while (n>0):
   a=n%10
   rep=(rep*10)+a
   n=n//10
if(temp==rep):
   print("Is palindrome")
else:
   print("Is not palindrome")

#hexa-decimal to decimal
n=int(input("Number:"))
temp=n
rep=0
base=1
while (n>0):
   a=n%10
   rep=(rep*base)+a
   n=n//10
   base=base*2
if(temp==rep):
   print("Is palindrome")
else:
   print("Is not palindrome")