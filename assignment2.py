a=float(input("enter first number: "))
b=float(input("enter second number: "))

print("1. addition (+)")
print("2. subtraction (-)")
print("3. multiplication (*)")
print("4. modulo (%)")
print("5. exponentiation (**)")
print("6. floor Division (//)")
print("7. division (/)")

x=int(input("enter your choice: "))

if x==1:
    print(a+b)

elif x==2:
    print(a-b)

elif x==3:
    print(a*b)

elif x==4:
    print(a%b)

elif x==5:
    print(a**b)

elif x==6:
    print(a//b)

elif x==7:
    print(a/b)

else:
    print("Invalid choice")