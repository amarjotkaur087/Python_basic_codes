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
