user1 = set();user2 = set()
n1 = int(input("ENTER NO OF COURSES OF FIRST USER:"))
for i in range(0,n1):
    c1 = input("ENTER THE COURSE:")
    user1.add((c1))
n2 = int(input("ENTER NO OF COURSES OF SECOND USER:"))
for i in range(0,n2):
    c2 = input("ENTER THE COURSE:")
    user2.add((c2))
print("COURSES IN COMMON :",user1&user2)
s = user1-user2
print("THE COURSE SUGGESTED : ",s)
