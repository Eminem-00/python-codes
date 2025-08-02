f1=open('check.txt')
lin1=f1.readline()
print(lin1)

lin2=f1.readline()
print(lin2)
f1.close()


f1=open('check.txt')

list_of_lines=f1.readlines()
print(list_of_lines)
f1.close()


f1=open('check.txt')

print(f1.read(2))
print(f1.read(4))
print(f1.read())
f1.close()