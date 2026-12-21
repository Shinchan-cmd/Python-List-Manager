print ("Hii there welcome to the python list.....")
print ("This program supports max of 5 objects....")

a = input("Enter your first object of list: ")
b = input("Enter your second object of list: ")
c = input("Enter your third object of list: ")
d = input("Enter your fourth object of list: ")
e = input("Enter your fifth object of list: ")

l = [a, b, c, d, e]

d = input (str("Do you wish to add anything extra at the end?? \nAnswer in yes or no...."))

if d == "yes":
    ap = input("Enter your extra object.....")
    l.append(ap)
    print(l)
else:
    print(l)
s = input(str("Do you wish to remove any object from the list \nAnswer in yes or no...."))
if s == "yes":
    del1 = input(str("Which one do you wish to delete/remove?? Answer in first, second, third, fourth, fifth or sixth: "))
    if del1 == "first":
        l.pop(0)
    elif del1 == "second":
        l.pop(1)
    elif del1 == "third":
        l.pop(2)
    elif del1 == "fourth":
        l.pop(3)
    elif del1 == "fifth":
        l.pop(4)
    elif del1 == "sixth":
        l.pop(5)
    print(l)
else:
    print(l)
