f1=open('check.txt','w')
f1.write("Hi Brother\n")
f1.close()
f1=open('check.txt','a')
f1.write("H --- IGNORE ---\n")
f1.close()

f1=open('sample.txt','x')
f1.close()

import os
res=os.path.exists('check1.txt')
if res:
    print("File exists")
else:
    print("File does not exist")
    os.mkdir('check1.txt')
    print("File created")

import os
res=os.path.exists('chec.txt')
if res:
    print("File exists")
    os.rmdir('chec.txt')
    print("File removed")
else:
    print("File does not exist")


n=int(input("Enter the number of lines to write in file: "))
f1=open('check.txt')
for i in range(1, n+1):
    line=f1.readline()
    print(line)

f1=open('check.txt','a')
f1.write("If ur bad,Im ur Dad\n")
f1.close()


