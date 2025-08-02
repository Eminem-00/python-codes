list=list(map(int,input('Enter the list:').split()))
print("List:", list)
#finding the diffrence between the larhest and smalllest number in the list
if len(list) == 0:
    print("The list is empty. Cannot find the difference.")
else:
    largest = max(list)
    smallest = min(list)
    difference = largest - smallest
    print(f"The difference between the largest ({largest}) and smallest ({smallest}) numbers is: {difference}")