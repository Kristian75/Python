pH = float(input("Unesi pH vrijednost: "))

if pH <= 4.5:
    print("Jako kisela")
elif pH <= 6.5:
    print("Slabo kisela")
elif pH <= 7.5:
    print("Neutralna")
elif pH <= 9.5:
    print("Slabo lužnata")
elif pH <= 14:
    print("Jako lužnata")
else:
    print("pH nije u rasponu 0-14")
