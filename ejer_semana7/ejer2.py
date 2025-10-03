import random

secreto = random.randint(1,20)
intentos = 3
print("*********************************************************")
print("*            BIENVENIDOS AL JUEGO ADIVINADOR            *")
print("*   1. Usted deebe de adiviniar el numero del 1 al 20   *")
print("*   2. Usted tiene 3 intentos                           *")
print("*   3. Se le proporcionara una pista por cada falla     *")
print("*********************************************************")

while intentos >0:
    num = int(input("\nIngrese número: "))

    if num == secreto:
        print("\nAdivinaste el numero!")
        break
    else:
        intentos-=1
        if num < secreto:
            print(f"Pista: El numero es mayor. Usted tiene {intentos} intentos ")
        else:
            print(f"Pista: El numero es menor. Usted tiene {intentos} intentos ")
else: print("\nNo lograste adivinar el número ",secreto)
