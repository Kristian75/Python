n = int(input("Unesi n: "))

print("Parni brojevi:")
for i in range(0, n+1):
    if i % 2 == 0:
        print(i)

print("Neparni brojevi:")
neparni = []
for i in range(0, n+1):
    if i % 2 != 0:
        neparni.append(str(i))

print(",".join(neparni))
