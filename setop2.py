ap = set();sp = set()
n1 = int(input("ENTER NO OF AVAILABLE PRODUCTS:"))
for i in range(0,n1):
    a = input("ENTER THE PRODUCT:")
    ap.add((a))
n2 = int(input("ENTER NO OF SOLD PRODUCTS:"))
for i in range(0,n2):
    s = input("ENTER THE PRODUCT:")
    sp.add((s))
stock = ap-sp
print("THE PRODUCTS IN STOCK : ",stock)
print("THE PRODUCTS SOLD OUT : ",sp)
