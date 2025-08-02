list=list(map(int,input('enter the list:').split()))
#to find the octal equivalent of a number
print("List:", list)
for i in list:
    if i==0 | i==1 | i==2 | i==3 | i==4 | i==5 | i==6 | i==7:
        print(i, "is a octal number")
    else:
        print(i, "is not a octal number")
