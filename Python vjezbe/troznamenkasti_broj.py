n = int(input("Unesi troznamenkasti broj: "))

if n < 100 or n > 999:
    print("Broj nije troznamenkasti!")
    exit()

a = n // 100
b = (n // 10) % 10
c = n % 10

suma = a + b + c
umnozak = a * b * c

if suma == umnozak:
    print("Suma znamenaka jednaka je umnosku.")
else:
    print("Suma i umnozak nisu jednaki.")
