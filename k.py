n = int(input("Enter number: "))
pn = 1
while n > 0:
    if n & 1:
        print("Position of first set bit:", pn)
        break
    n = n >> 1
    pn += 1